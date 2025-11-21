// loder js
  // Wait for the DOM to fully load
  window.onload = function () {
    // Simulate loading by using a timeout function
    setTimeout(function () {
        // Once the page has loaded, hide the loader and show the content
        document.body.classList.add('show-content');
    },3000 ); // Wait for 3 seconds (3000 ms)
};
//loder js end