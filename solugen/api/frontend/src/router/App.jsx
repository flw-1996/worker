import { Suspense, lazy, useEffect } from 'react';
import { 
  RouterProvider, 
  createHashRouter,
  Navigate,
  useRouteError
} from 'react-router-dom';
import { useDispatch } from "react-redux";
import { setUserInfo } from "@/stores/user";
import { setStorage } from "@/utils/storage";
import Cookies from "js-cookie";
import { TOKEN } from "@/utils/config";
import { TOKEN_EXPIRE_TIME } from "@/utils/config";
import { ssoLogin } from "@/servers/api";
import { initTokenExpireCheck } from "@/utils/tokenExpireCheck";


const Login = lazy(() => import('@/views/login'));
const NotFound = lazy(() => import('@/views/error/error-404'));
const Home = lazy(() => import('@/views/home'));
const DocsViewer = lazy(() => import('@/views/login/docs'));
const TerminalPage = lazy(() => import('@/views/terminal'));

function ErrorBoundary() {
  const error = useRouteError();
  
  useEffect(() => {
    if (error?.message?.includes('Failed to fetch dynamically imported module')) {
      window.location.reload();
    }
  }, [error]);

  return <div style={{display:'flex',justifyContent:'center',alignItems:'center',height:'100vh'}}>Loading...</div>;
}

const router = createHashRouter(
  [
    {
      path: "/terminal",
      element: <TerminalPage />,
      errorElement: <ErrorBoundary />,
    },
    {
      path: "/",
      element: <Home />,
      errorElement: <ErrorBoundary />,
    },
    {
      path: "/login",
      element: <Login />,
      errorElement: <ErrorBoundary />,
    },
    {
      path: "/app",
      element: <Login />,
      errorElement: <ErrorBoundary />,
      children: [
        {
          path: "",
          element: <Navigate to="home" replace />,
        },
        {
          path: "home",
          element: <div>home-content</div>,
        },
        {
          path: "home-backup",
          element: <div>home-backup-content</div>,
        },
        {
          path: "login",
          element: <div>login-content</div>,
        },
        {
          path: "docs",
          element: <DocsViewer />,
        },
      ],
    },
    {
      path: "*",
      element: <NotFound />,
    },
  ],
  {
    future: {
      v7_startTransition: true,
      v7_relativeSplatPath: true,
      v7_fetcherPersist: true,
      v7_normalizeFormMethod: true
    }
  }
);

function App() {
  const dispatch = useDispatch();
  
  useEffect(() => {
    // 初始化token过期检查
    initTokenExpireCheck();

    const hashParams = new URLSearchParams(window.location.hash.split('?')[1] || '');
    const searchParams = new URLSearchParams(window.location.search);
    
    const ssoSuccess = hashParams.get('sso_success') || searchParams.get('sso_success');
    const userData = hashParams.get('data') || searchParams.get('data');
    const error = hashParams.get('error') || searchParams.get('error');

    // 检查是否是 SSO 回调
    if (ssoSuccess || error) {
      // SSO 回调逻辑
    } else {
      // 非 SSO 访问，检查登录状态
      const isAuthenticated = Cookies.get(TOKEN);
      const currentPath = window.location.hash.slice(1) || '/';
      
      if (!isAuthenticated && currentPath === '/') {
        window.location.href = window.location.origin + '/#/login';
        return;
      }
    }
    


    if (ssoSuccess && userData) {
      try {
        const decodedData = JSON.parse(atob(userData));
        const { token, eid, email, name, id } = decodedData;

        ssoLogin({ eid, email, name }).then(response => {
          if (response && response.code === 200) {

            Cookies.set(TOKEN, token, { expires: new Date(Date.now() + TOKEN_EXPIRE_TIME) });
            const userInfo = { ...response.data, username: response.data.user_name };
            dispatch(setUserInfo(userInfo));
            setStorage("userInfo", JSON.stringify(userInfo));
            setStorage("loginTime", Date.now());
            Cookies.set("userInfo", JSON.stringify(userInfo), {
              expires: new Date(Date.now() + TOKEN_EXPIRE_TIME),
            });
            
            window.location.href = window.location.origin + '/#/';
          } else {
            sessionStorage.setItem('sso_error', 'sso_verification_failed');
            window.location.href = window.location.origin + '/#/login';
          }
        }).catch(error => {
          sessionStorage.setItem('sso_error', 'sso_verification_error');
          window.location.href = window.location.origin + '/#/login';
        });
        
        return;
      } catch (err) {
      }
    } else if (error) {
      sessionStorage.setItem('sso_error', error);
      window.location.href = window.location.origin + '/#/login';
      return;
    }

    if (!ssoSuccess) {
      const isAuthenticated = Cookies.get(TOKEN) || localStorage.getItem('token');
      const currentPath = window.location.hash.slice(1) || '/'; 
      
      // 移除自动重定向，让用户可以访问首页
      // if (!isAuthenticated && currentPath === '/') {
      //   window.location.href = window.location.origin + '/#/login';
      // }
    }
  }, [dispatch]);

  return (
    <Suspense fallback={<div style={{display:'flex',justifyContent:'center',alignItems:'center',height:'100vh'}}>Loading...</div>}>
      <RouterProvider 
        router={router}
        future={{ v7_startTransition: true }}
      />
    </Suspense>
  );
}



export default App;
    