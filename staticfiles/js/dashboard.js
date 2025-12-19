document.getElementById("productForm").addEventListener("submit", function(event) {
    event.preventDefault();

    const name = document.getElementById("name").value;
    const price = document.getElementById("price").value;

    const row = document.createElement("tr");
    row.innerHTML = `<td>${name}</td><td>$${price}</td>
        <td>
            <button onclick="editProduct(this)">Edit</button>
            <button class="delete" onclick="deleteProduct(this)">Delete</button>
        </td>`;

    document.getElementById("productList").appendChild(row);
});

function editProduct(button) {
    const row = button.parentNode.parentNode;
    const name = row.cells[0].innerText;
    const price = row.cells[1].innerText.substring(1);

    document.getElementById("name").value = name;
    document.getElementById("price").value = price;

    row.remove();
}

function deleteProduct(button) {
    button.parentNode.parentNode.remove();
}
