import React from "react";
import { Controlled as CodeMirror } from "react-codemirror2";
import { loadPyodide } from "pyodide";
import { useState } from "react";
import { useEffect } from "react";

function CodeEditor({
  label,
  name,
  value,
  isShow = true,
  dependsOn,
  formData,
  span,
  language = "python",
  onChange,
  readOnly = false,
  ...props
}) {
  const [code, setCode] = useState(value || "");
  const [pyodide, setPyodide] = useState(null);

  useEffect(() => {
    let isMounted = true; // 用于跟踪组件是否仍然挂载
    async function loadPyodideInstance() {
      if (language === "python") {
        const pyodideInstance = await loadPyodide({
          indexURL: "https://cdn.jsdelivr.net/pyodide/v0.26.3/full/",
        });
        if (isMounted) {
          setPyodide(pyodideInstance);
        }
      }
    }
    loadPyodideInstance();
    return () => {
      isMounted = false; // 清理函数，防止内存泄漏
      setPyodide(null); // 清理 pyodide 实例
    };
  }, [language]);

  useEffect(() => {
    setCode(value);
  }, [value]);

  const lintPython = (text) => {
    if (!pyodide || language !== "python") return [];
    try {
      pyodide.runPython(text);
      return [];
    } catch (err) {
      const lineIndex = err.lineNumber - 1;
      const lines = text.split("\n");
      return [
        {
          from: { line: lineIndex, ch: 0 }, // 更新这里
          to: {
            line: lineIndex,
            ch: lines[lineIndex] ? lines[lineIndex].length : 0, // 更新这里，添加检查
          },
          message: err.message,
          severity: "error",
        },
      ];
    }
  };

  const getLintOption = () => {
    switch (language) {
      case "python":
        return { getAnnotations: lintPython, async: true };
      case "javascript":
      case "json":
      case "css":
      case "html":
        return true;
      default:
        return false;
    }
  };

  const codeMirrorOptions = React.useMemo(
    () => ({
      mode: language,
      theme: "material",
      lineNumbers: true,
      viewportMargin: Infinity,
      lint: getLintOption(),
      foldGutter: true, // 启用折叠按钮
      gutters: [
        "CodeMirror-lint-markers",
        "CodeMirror-foldgutter",
        "CodeMirror-foldgutter-folded",
        "CodeMirror-foldgutter-open",
      ], // 添加折叠标记
      readOnly,
    }),
    [language, readOnly]
  );

  return (
    <CodeMirror
      value={code}
      options={codeMirrorOptions} // 使用缓存的选项
      onBeforeChange={(editor, data, value) => {
        // setCode(value);
        onChange &&
          onChange({
            target: {
              name,
              value,
            },
          });
      }}
      {...props}
    />
  );
}

CodeEditor.propTypes = {};

export default CodeEditor;
