
document.addEventListener("DOMContentLoaded", function () {

    const addFarmBtn = document.getElementById("addFarmBtn");
    const farmGrid = document.getElementById("farmGrid");
    const totalFarms = document.getElementById("totalFarms");

    let farms = [];

    // Create Farm Form Modal
    const modal = document.createElement("div");
    modal.className = "farm-modal";

    modal.innerHTML = `
        <div class="farm-modal-content">

            <div class="modal-header">
                <h2>Add New Farm</h2>
                <button type="button" class="close-modal" id="closeFarmModal">
                    &times;
                </button>
            </div>

            <form id="farmForm">

                <label>Farm Name</label>
                <input type="text" id="farmName" placeholder="Enter farm name" required>

                <label>Location</label>
                <input type="text" id="farmLocation" placeholder="Enter farm location" required>

                <label>District</label>
                <input type="text" id="farmDistrict" placeholder="Enter district" required>

                <label>Total Area</label>
                <input type="number" id="farmArea" placeholder="Enter total area" min="0.01" step="0.01" required>

                <label>Area Unit</label>
                <select id="areaUnit">
                    <option value="acre">Acre</option>
                    <option value="kanal">Kanal</option>
                </select>

                <label>Description</label>
                <textarea id="farmDescription" placeholder="Enter farm description"></textarea>

                <div class="modal-actions">
                    <button type="button" class="cancel-btn" id="cancelFarm">
                        Cancel
                    </button>

                    <button type="submit" class="save-btn">
                        Save Farm
                    </button>
                </div>

            </form>
        </div>
    `;

    document.body.appendChild(modal);

    // Open Modal
    addFarmBtn.addEventListener("click", function () {
        modal.style.display = "flex";
    });

    // Close Modal
    function closeModal() {
        modal.style.display = "none";
    }

    document.getElementById("closeFarmModal").addEventListener("click", closeModal);
    document.getElementById("cancelFarm").addEventListener("click", closeModal);

    // Add Farm
    document.getElementById("farmForm").addEventListener("submit", function (event) {

        event.preventDefault();

        const farm = {
            name: document.getElementById("farmName").value.trim(),
            location: document.getElementById("farmLocation").value.trim(),
            district: document.getElementById("farmDistrict").value.trim(),
            area: document.getElementById("farmArea").value,
            unit: document.getElementById("areaUnit").value,
            description: document.getElementById("farmDescription").value.trim()
        };

        farms.push(farm);

        displayFarms();

        this.reset();
        closeModal();

    });

    // Display Farms
    function displayFarms() {

        farmGrid.innerHTML = "";

        totalFarms.textContent = farms.length;

        farms.forEach(function (farm) {

            const card = document.createElement("div");
            card.className = "farm-card";

            const heading = document.createElement("h3");
            heading.textContent = farm.name;

            const location = document.createElement("p");
            location.textContent = "Location: " + farm.location;

            const district = document.createElement("p");
            district.textContent = "District: " + farm.district;

            const area = document.createElement("p");
            area.textContent = "Area: " + farm.area + " " + farm.unit;

            const description = document.createElement("p");
            description.textContent = farm.description || "No description provided.";

            card.append(heading, location, district, area, description);

            farmGrid.appendChild(card);

        });

    }

});
