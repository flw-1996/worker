import { useNavigate } from "react-router-dom";
import { useDispatch } from "react-redux";
import { setOpenMenus } from "@/stores/menu";
import { setStorage } from "@/utils/storage";
function Error404(){
    const navigate =  useNavigate()
    const dispatch = useDispatch();
    function onBackHome() {
        dispatch(setOpenMenus([]));
        setStorage('openMenus', JSON.stringify([]));
        navigate("/");
    }
    return (
      <div style={{position:'relative', width:"100%",height:"100%"}}>
        <div
          style={{
            position: "absolute",
            top: "50%",
            left: "50%",
            transform: "translate(-50%, -50%)",
            textAlign: "center",
          }}
        >
          <i className="icon icon-econ" style={{ fontSize: "120px" }}></i>
          <p style={{ marginTop: "24px" }}>
            <i className="icon icon-info" style={{ marginRight: "4px" }}></i>
            Sorry, the page you visited does not exist.
          </p>
          <button className="btn primary" onClick={onBackHome}>
            Back Home
          </button>
        </div>
      </div>
    );
}

export default Error404;
