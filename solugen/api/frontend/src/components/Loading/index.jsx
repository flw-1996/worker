import { Loading } from "@dsi/react-eds";

const OLoading = ({ size = "large" }) => {
  return (
    <div
      style={{
        position: "absolute",
        height: "100%",
        width: "100%",
        zIndex: 999,
        backgroundColor: "#afafaf91",
      }}
    >
      <div
        style={{
          position: "absolute",
          height: "100%",
          width: "100%",
          top: 0,
          left: 0,
          transform: "translate( 50% , 50%)"
        }}
      >
        <Loading size={size} />
      </div>
    </div>
  );
};

export default OLoading;
