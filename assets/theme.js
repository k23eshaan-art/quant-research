/* No network requests. Storage is optional; the OS preference is the fallback. */
(function () {
  'use strict';
  try {
    var preference = localStorage.getItem('eshaan-theme');
    if (preference === 'light' || preference === 'dark') {
      document.documentElement.dataset.theme = preference;
    }
  } catch (error) { /* A blocked storage API must not prevent rendering. */ }
}());
