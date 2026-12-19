// Hexo 合併主題設定時，清單會跟主題範例混在一起；這裡把清單改成只用我們自己的。
hexo.on('generateBefore', () => {
  const c = hexo.theme.config;
  if (c.nav) c.nav.menu = [];
});
