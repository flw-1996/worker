import re
import html


async def process_stream_formatting(chunk_iterator, token_text=None, buffer_size=100):
    """Process MCG stream output with advanced formatting"""
    buffer = ""
    output_buffer = ""
    full_answer = ""
    first_output = True
    line_count = 0
    token_line_count = 0
    
    async for chunk in chunk_iterator:
        chunk = re.sub(r'\x1b\[1m(.*?)\x1b\[22m', r'**\1**', chunk)
        ansi_escape = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')
        chunk = ansi_escape.sub('', chunk)
        
        buffer += chunk
        lines = buffer.split('\n')
        buffer = lines[-1]
        
        for line in lines[:-1]:
            ansi_escape = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')
            line = ansi_escape.sub('', line)
            line = html.unescape(line)
            cleaned_line = re.sub(r'^(&gt;|>|\||\u2502)\s*', '', line)

            if token_line_count > 0:
                token_line_count = 0
                output = (token_text if token_text else cleaned_line) + '\n'
                output_buffer += output
                full_answer += output
                continue
            
            if 'Token Percentage' in cleaned_line or 'Context Token Usage' in cleaned_line or 'Token Usage' in cleaned_line:
                if token_text:
                    token_line_count = 1
            

            if '<strong>' not in cleaned_line:
                titles = ['Context Token Usage']
                for title in titles:
                    pattern = rf'{re.escape(title)}([^:]*):'
                    if re.search(pattern, cleaned_line):
                        cleaned_line = re.sub(pattern, rf'<strong>{title}\1:</strong>', cleaned_line, count=1)
                        break

            cleaned_line = re.sub(r'`([^`]+)`', r'<code>\1</code>', cleaned_line)

            output = cleaned_line + '\n'
            output_buffer += output
            full_answer += output
            line_count += 1

        if first_output:
            if len(output_buffer) >= buffer_size:
                yield output_buffer, full_answer
                output_buffer = ""
                first_output = False
                line_count = 0
        else:
            if line_count >= 2:
                yield output_buffer, full_answer
                output_buffer = ""
                line_count = 0

    if output_buffer:
        yield output_buffer, full_answer
        output_buffer = ""

    if buffer.strip():
        ansi_escape = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')
        cleaned_buffer = ansi_escape.sub('', buffer)
        cleaned_buffer = re.sub(r'^(&gt;|>|\||\u2502)\s*', '', cleaned_buffer)
        if token_line_count > 0 and token_text:
            cleaned_buffer = token_text
        elif '<strong>' not in cleaned_buffer:
            titles = ['Context Token Usage']
            for title in titles:
                pattern = rf'{re.escape(title)}([^:]*):'
                if re.search(pattern, cleaned_buffer):
                    cleaned_buffer = re.sub(pattern, rf'<strong>{title}\1:</strong>', cleaned_buffer, count=1)
                    break
        full_answer += cleaned_buffer + '\n'
        yield cleaned_buffer + '\n', full_answer


async def process_kirocli_stream(chunk_iterator, token_text=None):
    """Process TRG stream output with basic formatting"""
    buffer = ""
    full_answer = ""
    token_line_count = 0
    
    async for chunk in chunk_iterator:
        chunk = re.sub(r'\x1b\[1m(.*?)\x1b\[22m', r'**\1**', chunk)
        ansi_escape = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')
        chunk = ansi_escape.sub('', chunk)
        
        buffer += chunk
        lines = buffer.split('\n')
        buffer = lines[-1]
        
        for line in lines[:-1]:
            ansi_escape = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')
            line = ansi_escape.sub('', line)
            line = html.unescape(line)
            cleaned_line = re.sub(r'^(&gt;|>|\||\u2502)\s*', '', line)

            if token_line_count > 0:
                token_line_count = 0
                output = (token_text if token_text else cleaned_line) + '\n'
                full_answer += output
                yield output
                continue

            if token_text and ('Token Percentage' in cleaned_line or 'Context Token Usage' in cleaned_line or 'Token Usage' in cleaned_line):
                token_line_count = 1

            output = cleaned_line + '\n'
            full_answer += output
            yield output
    
    if buffer.strip():
        ansi_escape = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')
        cleaned_buffer = ansi_escape.sub('', buffer)
        cleaned_buffer = html.unescape(cleaned_buffer)
        cleaned_buffer = re.sub(r'^(&gt;|>|\||\u2502)\s*', '', cleaned_buffer)
        if token_line_count > 0 and token_text:
            cleaned_buffer = token_text
        full_answer += cleaned_buffer + '\n'
        yield cleaned_buffer + '\n'
