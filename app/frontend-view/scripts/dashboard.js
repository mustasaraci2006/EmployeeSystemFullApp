const API_BASE_URL = 'http://localhost:5000';
DocumentFragment.addEventListener('DOMContentLoaded', () => {
    if (!localStorage.getItem("access_token")) {
        window.location.href = "index.html";
        return;
    }
    //TODO:check toekn expiration

    //fetch for data
    fetchEmployees();
    featchDepartments();
})
// auth header
function getAuthHeader() {
    const token = localStorage.getItem("access_token");
    return {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
    }
}
function logout() {
    localStorage.removeItem("access_token");
    window.location.href = "index.html";
}
function byId(element){
    return document.getElementById(element);
}

//departments
async function featchDepartments() {
    try {
        const response = await fetch(`${API_BASE_URL}/departments/`, {
            headers: getAuthHeader()
        });
        if (response.status === 401) {
            logout();
        }
        const result = await response.json();
        const list = document.getElementById("departments-list");
        list.innerHTML = "";
        result.data.array.forEach(dept=> {
            const li = document.createElement("li");
            li.innerHTML = `
                <div class='text'>${dept.name} - ${dept.description}</div>
                <div class='action-btns'>
                    <button class='btn-delete' 
                    onclick="editDepartment(${dept.id})">Del
                    </button>
                </div>
                `; 
            list.appendChild(li);
        });
    }catch (error) {
        console.error(error);
    }
}

async function addDepartment() {
    const name = byId("dept-name").value;
    const description = byId("dept-description").value;

    await fetch(`${API_BASE_URL}/departments/add`, {
        method: 'POST',
        headers: getAuthHeader(),
        body: JSON.stringify({ name, description })
    })
    byId("dept-name").value = '';
    byId("dept-description").value = '';
    featchDepartments();
}

async function deleteDepartment(id) {
    await fetch(`${API_BASE_URL}/departments/${id}`, {
        method: 'DELETE',
        headers: getAuthHeader()
    });
    featchDepartments();
}
//employees
async function fetchEmployees() {
    try {
        const response = await fetch(`${API_BASE_URL}/employees/`, {
            headers: getAuthHeader()
        });
        if (response.status === 401) {
            logout();
        }
        const result = await response.json();
        const list = document.getElementById("employees-list");
        list.innerHTML = "";
        result.data.array.forEach(emp=> {
            const li = document.createElement("li");
            li.innerHTML = `
                <div class='text'>${emp.name} - ${emp.surname} - ${emp.department}</div>
                <div class='action-btns'>
                    <button class='btn-delete' 
                    onclick="deleteEmployee(${emp.id})">Del
                    </button>
                </div>
                `; 
            list.appendChild(li);
        });
    }catch (error) {
        console.error(error);
    }
}

async function addEmployee() {
    const data={
        name :byId("emp-name").value,
        surname :byId("emp-surname").value,
        department :byId("emp-department").value,
        salary :byId("emp-salary").value,
        password :byId("emp-password").value
    }
    await fetch(`${API_BASE_URL}/employees/add`, {
        method: 'POST',
        headers: getAuthHeader(),
        body: JSON.stringify(data)
    })
    byId("emp-name").value = "";
    byId("emp-surname").value = "";
    byId("emp-department").value = "";
    byId("emp-salary").value = "";
    byId("emp-password").value = "";
    fetchEmployees();
}

async function deleteEmployee(id) {
    await fetch(`${API_BASE_URL}/employees/${id}`, {
        method: 'DELETE',
        headers: getAuthHeader()
    });
    fetchEmployees();
}