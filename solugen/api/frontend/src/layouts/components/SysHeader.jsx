import { useCommonStore } from "#/useCommonStore";

function SysHeader() {
  const { username } = useCommonStore();
  return (
    <header className="sysbar">
      <div className="items-container">
        <div className="item">
          <span className="product" style={{display:'flex', alignItems:'center', gap:'6px'}}>
            <svg width="22" height="22" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
              <circle cx="50" cy="50" r="50" fill="#0082F0"/>
              <rect x="28" y="28" width="44" height="9" rx="2" fill="white"/>
              <rect x="28" y="45" width="36" height="9" rx="2" fill="white"/>
              <rect x="28" y="63" width="44" height="9" rx="2" fill="white"/>
            </svg>
            SOLUGEN
          </span>
          <span className="acronym" style={{display:'flex', alignItems:'center', gap:'6px'}}>
            <svg width="22" height="22" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
              <circle cx="50" cy="50" r="50" fill="#0082F0"/>
              <rect x="28" y="28" width="44" height="9" rx="2" fill="white"/>
              <rect x="28" y="45" width="36" height="9" rx="2" fill="white"/>
              <rect x="28" y="63" width="44" height="9" rx="2" fill="white"/>
            </svg>
            SOLUGEN
          </span>
        </div>
        <div className="nav">
        </div>
      </div>
      <div className="items-container">
        <div className="item notification-log-trigger">
          <span className="notification-log-number"></span>
          <i className="icon icon-notification"></i>
          <i className="icon icon-notification-ring"></i>
        </div>
        <div className="item hover settings-trigger">
          <i className="icon icon-profile"></i>
          <span>{username}</span>
        </div>
      </div>
    </header>
  );
}

export default SysHeader;
