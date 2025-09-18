document.addEventListener("DOMContentLoaded", function() {
  if (typeof GLightbox !== "undefined") {
    GLightbox({ selector: ".glightbox" });
  }

  const scrollspyElements = document.querySelectorAll(
    "#culture-nav-container, #nature-nav-container, #people-nav-container, #language-nav-container, #foods-nav-container"
  );
  scrollspyElements.forEach((container) => {
    container.classList.add("position-relative");
  });
  document.body.setAttribute("data-bs-spy", "scroll");
  document.body.setAttribute("data-bs-target", ".nav-pills");
  document.body.setAttribute("data-bs-offset", "100");
  bootstrap.ScrollSpy.getInstance(document.body) || new bootstrap.ScrollSpy(document.body, {
    target: ".nav-pills",
    offset: 100,
  });

  const mapDiv = document.getElementById("map");
  if (mapDiv) {
    const map = L.map("map").setView([34.5553, 69.2075], 6); 
    L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
      attribution: '© OpenStreetMap contributors',
    }).addTo(map);

    L.marker([34.821, 69.096]).addTo(map).bindPopup("Band-e-Amir Lakes");
    L.marker([34.821, 68.743]).addTo(map).bindPopup("Bamiyan Valley");
  }
});
