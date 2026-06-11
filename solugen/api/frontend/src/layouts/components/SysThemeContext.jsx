import { createContext, useContext, useMemo } from 'react';
import { theme } from 'antd';

const { defaultAlgorithm, darkAlgorithm, compactAlgorithm } = theme;

const ThemeContext = createContext({
  usedTheme: [1, 0],
  updateTheme: () => {},
  algorithm: darkAlgorithm
});

export const ThemeProvider = ({ children, themeConfig }) => {
  const algorithmMap = [defaultAlgorithm, darkAlgorithm, compactAlgorithm];
  
  const value = useMemo(() => ({
    usedTheme: themeConfig?.usedTheme || [1, 0],
    updateTheme: themeConfig?.updateTheme || (() => {}),
    algorithm: algorithmMap[themeConfig?.usedTheme?.[0] || 1]
  }), [themeConfig]);

  return (
    <ThemeContext.Provider value={value}>
      {children}
    </ThemeContext.Provider>
  );
};

export const useThemeContext = () => {
  const context = useContext(ThemeContext);
  if (!context) {
    throw new Error('useThemeContext must be used within a ThemeProvider');
  }
  return context;
};

export default ThemeContext;