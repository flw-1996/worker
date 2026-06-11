import { uniqueId } from "lodash";
import React, { Component } from "react";
import Editor from "wangeditor";
import "@wangeditor/editor/dist/css/style.css";
import "./editor.less"

export default class WangEditor extends Component {
  //   static propTypes = {second: third}
  constructor(props) {
    super(props);
    this.state = { editorId: uniqueId(), editor: null };
  }
  componentDidUpdate() {
    if (this.props.value) {
      this.state.editor.txt.html(this.props.value);
    }
    if(this.props.disable){
      this.state.editor.disable()
    }
  }
  componentDidMount() {
    
    if(!this.state.editor){
      this.state.editor = new Editor(`#editor${this.state.editorId}`);
      this.state.editor.config.lang = "en";
      this.state.editor.config.onchange = (html) => {
        this.props.onChange(html);
      };
      this.state.editor.create();
    }
  }
  componentWillUnmount(){
    if(this.state.editor){
      // this.state.editor.destroy()
    }
  }

  render() {
    return <div className="editor" id={`editor${this.state.editorId}`}></div>;
  }
}
