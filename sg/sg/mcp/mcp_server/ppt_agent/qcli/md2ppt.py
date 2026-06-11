#!/usr/bin/env python3
import sys
import re
from pathlib import Path
from pptx import Presentation

NUMBERED_LIST_PATTERN = re.compile(r"^\d+\.\s+")
PPT_TEMPLATE_DIR = Path(__file__).parent / "template"

"""
- Dynamic escalation rules:
    * H2 followed by plain text -> that text becomes H3 (First Level)
    * H3 followed by plain text -> becomes H4 (Second Level)
    * successive plain -> deeper levels
    * H4/H5/H6 explicit headings supported (mapped to Second/Third/Fourth level)
    * Lists are children of the most recent "parent"; consecutive list items keep the same level
"""
CONTENT_PH_NAME = "Content Placeholder 2"
LAYOUT_TITLE_1COL = "Title and 1 column"
LAYOUT_END = "Black logo end slide"


def find_layout(prs, name):
    for layout in prs.slide_layouts:
        try:
            if layout.name == name:
                return layout
        except Exception:
            continue

    return None

def delete_slides(prs, start_idx, end_idx):
    """Delete slides from start_idx to end_idx inclusive (reverse order). Validate indices."""

    total = len(prs.slides)
    if start_idx < 0 or end_idx < start_idx or end_idx >= total:
        print(f"Warning: invalid delete range start={start_idx}, end={end_idx}, total={total}. Skipped.")
        return

    sldIds = list(prs.slides._sldIdLst)
    for i in range(end_idx, start_idx - 1, -1):
        rId = sldIds[i].rId
        try:
            prs.part.drop_rel(rId)
        except Exception as e:
            print(f"Warning: failed to drop_rel for slide {i}, rId={rId}: {e}")

        try:
            prs.slides._sldIdLst.remove(sldIds[i])
        except ValueError:
            print(f"Warning: slide element {i} already removed.")
        except Exception as e:
            raise RuntimeError(f"Error removing slide {i}: {e}")

def get_content_placeholder(slide, name=CONTENT_PH_NAME):
    """Return the content placeholder object by name, or None."""

    for ph in slide.placeholders:
        if getattr(ph, "name", "") == name:
            return ph

    return None

def write_content_to_placeholder(slide, content_list, placeholder_name=CONTENT_PH_NAME):
    """
    Write content_list to slide's content placeholder (by name).
    content_list: list of tuples (logical_level, text)
      logical_level: 1 => First Level, 2 => Second Level, ...
    Map to pptx p.level = logical_level - 1.
    Use paragraphs[0] for first item to avoid empty first-line.
    """

    ph = get_content_placeholder(slide, placeholder_name)
    if ph is None:
        raise ValueError(f"Content placeholder '{placeholder_name}' not found on slide!")

    # clear existing content
    ph.text = ""
    tf = ph.text_frame

    first = True
    for lvl, txt in content_list:
        if lvl is None or lvl < 1:
            lvl = 1

        ppt_lvl = max(0, lvl - 1)

        if first:
            p = tf.paragraphs[0]
            p.text = txt
            try:
                p.level = ppt_lvl
            except Exception:
                pass
            first = False
        else:
            p = tf.add_paragraph()
            p.text = txt
            try:
                p.level = ppt_lvl
            except Exception:
                pass

# ---------------- main conversion ----------------
def markdown_to_ppt(md_path, template_path, output_path):
    prs = Presentation(template_path)

    # Keep only the first slide (title page)
    if len(prs.slides) > 1:
        delete_slides(prs, 1, len(prs.slides) - 1)

    # Find layouts
    layout_title_1col = find_layout(prs, LAYOUT_TITLE_1COL)
    layout_end = find_layout(prs, LAYOUT_END)
    if layout_title_1col is None:
        raise RuntimeError(f"Layout '{LAYOUT_TITLE_1COL}' not found in template.")

    if layout_end is None:
        raise RuntimeError(f"Layout '{LAYOUT_END}' not found in template.")

    # Read markdown lines (strip newline on right)
    with open(md_path, "r", encoding="utf-8") as f:
        lines = [line.rstrip() for line in f]

    homepage = prs.slides[0]
    h1_seen = False
    i = 0
    n = len(lines)

    while i < n:
        s = lines[i].strip()
        if s == "":
            i += 1
            continue

        # H1 -> homepage title
        if s.startswith("# "):
            if h1_seen:
                print("Warning: extra H1 ignored.")
            else:
                homepage.shapes.title.text = s[2:].strip()
                h1_seen = True
            i += 1
            continue

        # H2 -> start a section; process lines under this H2 until next H2 (or EOF)
        if s.startswith("## "):
            current_h2 = s[3:].strip()
            i += 1

            # process lines inside this H2 block
            while i < n:
                s2 = lines[i].strip()
                if s2 == "":
                    i += 1
                    continue

                if s2.startswith("## "):
                    break  # next H2 -> break to outer loop

                # Explicit H3
                if s2.startswith("### "):
                    # create new slide with H2 as title
                    new_slide = prs.slides.add_slide(layout_title_1col)
                    new_slide.shapes.title.text = current_h2

                    # start content_list with H3 as First Level
                    content = []
                    base_level = 1  # logical level for H3 content
                    content.append((base_level, s2[4:].strip()))
                    last_content_type = "header"
                    last_logical = base_level
                    i += 1

                    # collect subsequent lines under this H3 until next H3 or next H2
                    while i < n:
                        s3 = lines[i].strip()
                        if s3 == "":
                            i += 1
                            continue

                        if s3.startswith("## ") or s3.startswith("### "):
                            break

                        # explicit H4/H5/H6 lines inside H3
                        if s3.startswith("#### "):
                            lvl_map = 2
                            content.append((lvl_map, s3[5:].strip()))
                            last_content_type = "plain"
                            last_logical = lvl_map
                            i += 1
                            continue

                        if s3.startswith("##### "):
                            lvl_map = 3
                            content.append((lvl_map, s3[6:].strip()))
                            last_content_type = "plain"
                            last_logical = lvl_map
                            i += 1
                            continue

                        if s3.startswith("###### "):
                            lvl_map = 4
                            content.append((lvl_map, s3[7:].strip()))
                            last_content_type = "plain"
                            last_logical = lvl_map
                            i += 1
                            continue

                        # list item?
                        if s3.startswith("- "):
                            if last_content_type == "plain":
                                lvl = last_logical + 1
                            elif last_content_type == "list":
                                lvl = last_logical
                            else:
                                lvl = base_level + 1
                            content.append((lvl, s3[2:].strip()))
                            last_content_type = "list"
                            last_logical = lvl
                        elif NUMBERED_LIST_PATTERN.match(s3):
                            if last_content_type == "plain":
                                lvl = last_logical + 1
                            elif last_content_type == "list":
                                lvl = last_logical
                            else:
                                lvl = base_level + 1
                            txt = NUMBERED_LIST_PATTERN.sub("", s3).strip()
                            content.append((lvl, txt))
                            last_content_type = "list"
                            last_logical = lvl
                        else:
                            # plain text -> escalate
                            if last_content_type in (None, "header"):
                                lvl = base_level + 1
                            else:
                                lvl = last_logical + 1
                            content.append((lvl, s3))
                            last_content_type = "plain"
                            last_logical = lvl

                        i += 1

                    # write this H3 slide
                    write_content_to_placeholder(new_slide, content)
                    continue  # remain inside H2-block

                # If starts with explicit H4/H5/H6 (without explicit H3 above),
                # treat as an implicit H3 slide that contains the H4/H5/H6 as content.
                if s2.startswith("#### ") or s2.startswith("##### ") or s2.startswith("###### "):
                    new_slide = prs.slides.add_slide(layout_title_1col)
                    new_slide.shapes.title.text = current_h2
                    content = []
                    last_content_type = None
                    last_logical = None

                    # process the run including the H4/H5/H6 line first
                    while i < n:
                        s3 = lines[i].strip()
                        if s3 == "":
                            i += 1
                            continue

                        if s3.startswith("## "):
                            break

                        # If encountering H3 or another H4/H5/H6 break? We include H4/H5/H6, break only on H2
                        if s3.startswith("### "):
                            break

                        # explicit H4/H5/H6
                        if s3.startswith("#### "):
                            content.append((2, s3[5:].strip()))
                            last_content_type = "plain"
                            last_logical = 2
                            i += 1
                            continue

                        if s3.startswith("##### "):
                            content.append((3, s3[6:].strip()))
                            last_content_type = "plain"
                            last_logical = 3
                            i += 1
                            continue

                        if s3.startswith("###### "):
                            content.append((4, s3[7:].strip()))
                            last_content_type = "plain"
                            last_logical = 4
                            i += 1
                            continue

                        # list or plain under this implicit block
                        if s3.startswith("- "):
                            if last_content_type == "plain":
                                lvl = last_logical + 1
                            elif last_content_type == "list":
                                lvl = last_logical
                            else:
                                lvl = 2  # child of implicit H3
                            content.append((lvl, s3[2:].strip()))
                            last_content_type = "list"
                            last_logical = lvl
                        elif NUMBERED_LIST_PATTERN.match(s3):
                            if last_content_type == "plain":
                                lvl = last_logical + 1
                            elif last_content_type == "list":
                                lvl = last_logical
                            else:
                                lvl = 2
                            txt = NUMBERED_LIST_PATTERN.sub("", s3).strip()
                            content.append((lvl, txt))
                            last_content_type = "list"
                            last_logical = lvl
                        else:
                            if last_content_type is None:
                                # first plain under implicit H3: treat as H3 (First Level)
                                content.append((1, s3))
                                last_content_type = "plain"
                                last_logical = 1
                            else:
                                lvl = (last_logical or 1) + 1
                                content.append((lvl, s3))
                                last_content_type = "plain"
                                last_logical = lvl
                            # continue
                        i += 1

                    write_content_to_placeholder(new_slide, content)
                    continue  # continue inside H2-block

                # Not an explicit H3 and not an explicit H4/H5/H6 -> implicit H3 block
                new_slide = prs.slides.add_slide(layout_title_1col)
                new_slide.shapes.title.text = current_h2
                content = []
                base_level = 1
                last_content_type = None
                last_logical = None

                while i < n:
                    s3 = lines[i].strip()
                    if s3 == "":
                        i += 1
                        continue
                    if s3.startswith("## ") or s3.startswith("### "):
                        break
                    # support explicit H4/H5/H6 appearing here as deeper headers
                    if s3.startswith("#### "):
                        content.append((2, s3[5:].strip()))
                        last_content_type = "plain"
                        last_logical = 2
                        i += 1
                        continue
                    if s3.startswith("##### "):
                        content.append((3, s3[6:].strip()))
                        last_content_type = "plain"
                        last_logical = 3
                        i += 1
                        continue
                    if s3.startswith("###### "):
                        content.append((4, s3[7:].strip()))
                        last_content_type = "plain"
                        last_logical = 4
                        i += 1
                        continue

                    if s3.startswith("- "):
                        if last_content_type == "plain":
                            lvl = last_logical + 1
                        elif last_content_type == "list":
                            lvl = last_logical
                        else:
                            lvl = base_level + 1
                        content.append((lvl, s3[2:].strip()))
                        last_content_type = "list"
                        last_logical = lvl
                    elif NUMBERED_LIST_PATTERN.match(s3):
                        if last_content_type == "plain":
                            lvl = last_logical + 1
                        elif last_content_type == "list":
                            lvl = last_logical
                        else:
                            lvl = base_level + 1
                        txt = NUMBERED_LIST_PATTERN.sub("", s3).strip()
                        content.append((lvl, txt))
                        last_content_type = "list"
                        last_logical = lvl
                    else:
                        if last_content_type is None:
                            content.append((base_level, s3))
                            last_content_type = "plain"
                            last_logical = base_level
                        else:
                            lvl = (last_logical or base_level) + 1
                            content.append((lvl, s3))
                            last_content_type = "plain"
                            last_logical = lvl
                    i += 1

                write_content_to_placeholder(new_slide, content)
                continue  # continue inside H2-block

            # finished processing H2 block
            continue

        # outside any section, skip
        i += 1

    # append end slide
    if layout_end is not None:
        prs.slides.add_slide(layout_end)

    prs.save(output_path)
    print(f"Saved output presentation to: {output_path}")


def get_ppt_templates():
    templates = []
    if PPT_TEMPLATE_DIR.exists():
        for file in PPT_TEMPLATE_DIR.glob("*.pptx"):
            templates.append(file.name)
    return templates

def main():
    if len(sys.argv) < 3:
        print("Usage: md2ppt.py <input.md> <output.pptx>")
        return

    templates = get_ppt_templates()
    if not templates:
        print(f"Error: No PPT templates found in {PPT_TEMPLATE_DIR}")
        return

    templates_str = "\n".join([f"{i}. {template}" for i, template in enumerate(templates, 1)])
    print(f"PPT Templates List:\n{templates_str}\nPlease input an index to select a template: ")

    while True:
        user_input = input()
        if user_input.isdigit():
            template_idx = int(user_input)
            if 1 <= template_idx <= len(templates):
                break
            print(f"Invalid template choice: {template_idx}\nPlease select 1-{len(templates)}.")
        else:
            print("Please input the template index.")

    selected_template = templates[template_idx - 1]
    template_fullpath = str(PPT_TEMPLATE_DIR / selected_template)
    md_fullpath = sys.argv[1]
    md_file = Path(md_fullpath)
    if not md_file.exists():
        print(f"File not found: {md_fullpath}\nPlease check the path and try again.")
        return

    output_arg = Path(sys.argv[2])
    output_fullpath = str(output_arg if output_arg.is_absolute() else md_file.parent / output_arg)

    try:
        markdown_to_ppt(md_fullpath, template_fullpath, output_fullpath)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
