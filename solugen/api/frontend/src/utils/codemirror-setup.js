import 'codemirror/lib/codemirror.css';
import 'codemirror/theme/material.css';
import 'codemirror/mode/python/python';
import 'codemirror/mode/javascript/javascript';
import 'codemirror/mode/css/css';
import 'codemirror/mode/htmlmixed/htmlmixed';
import 'codemirror/addon/lint/lint.css';
import 'codemirror/addon/lint/lint';
import 'codemirror/addon/lint/javascript-lint';
import 'codemirror/addon/lint/json-lint';
import 'codemirror/addon/lint/css-lint';
import 'codemirror/addon/lint/html-lint';
import 'codemirror/addon/fold/foldgutter'; // 添加折叠按钮
import 'codemirror/addon/fold/brace-fold'; // 添加大括号折叠
import 'codemirror/addon/fold/indent-fold'; // 添加缩进折叠
import 'jshint/dist/jshint';
import { HTMLHint } from 'htmlhint';
import { JSHINT } from 'jshint';
import { EventEmitter } from 'events'; // 添加事件发射器的导入
// 确保全局可用
window.HTMLHint = HTMLHint;
window.JSHINT = JSHINT; // 确保 JSHINT 全局可用
window.EventEmitter = EventEmitter; // 确保 EventEmitter 全局可用