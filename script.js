// Student Dashboard - Interactive JavaScript

// API Base URL (Python backend)
const API_URL = 'http://localhost:5000/api';

// Fetch and Display Data from Backend
async function fetchStudentData() {
    try {
        const response = await fetch(`${API_URL}/alldata`);
        if (!response.ok) throw new Error('Server not available');
        const data = await response.json();
        renderDashboard(data);
    } catch (error) {
        console.error('Error fetching data:', error);
        // Fallback to static data if server not running
        loadStaticData();
    }
}

function renderDashboard(data) {
    // Render Student Info
    document.querySelector('.profile-section h3').textContent = data.student.name;
    document.querySelector('.student-id').textContent = `ID: ${data.student.id}`;
    document.querySelector('.avatar').textContent = getInitials(data.student.name);
    
    // Render Stats
    const stats = data.stats;
    document.querySelectorAll('.stat-card .stat-value')[0].textContent = stats.gpa;
    document.querySelectorAll('.stat-card .stat-value')[1].textContent = stats.totalCourses;
    document.querySelectorAll('.stat-card .stat-value')[2].textContent = stats.pendingAssignments;
    document.querySelectorAll('.stat-card .stat-value')[3].textContent = stats.completedAssignments;
    
    // Render Courses
    const courseList = document.querySelector('.course-list');
    courseList.innerHTML = data.courses.map(course => `
        <div class="course-card">
            <h4>${course.name}</h4>
            <p>${course.id} • ${course.instructor}</p>
            <span class="course-status ${course.status === 'Completed' ? 'completed' : ''}">${course.status}</span>
        </div>
    `).join('');
    
    // Render Assignments
    const assignmentList = document.querySelector('.assignment-list');
    assignmentList.innerHTML = data.assignments
        .filter(a => a.status === 'pending')
        .map(assignment => `
            <div class="assignment-item">
                <div>
                    <h4>${assignment.title}</h4>
                    <p>${assignment.course} • Due: ${formatDate(assignment.dueDate)}</p>
                </div>
                <span class="priority ${assignment.priority}">${assignment.priority}</span>
            </div>
        `).join('');
}

function getInitials(name) {
    return name.split(' ').map(n => n[0]).join('');
}

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' });
}

function updateDateTime() {
    const now = new Date();
    const options = { 
        weekday: 'long', 
        year: 'numeric', 
        month: 'long', 
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    };
    document.getElementById('datetime').textContent = now.toLocaleDateString('en-US', options);
}

// Static fallback data
function loadStaticData() {
    console.log('Using static data (server not available)');
    updateDateTime();
    setInterval(updateDateTime, 60000);
}

// Navigation click handler
document.querySelectorAll('.nav-item').forEach(item => {
    item.addEventListener('click', function(e) {
        e.preventDefault();
        document.querySelectorAll('.nav-item').forEach(i => i.classList.remove('active'));
        this.classList.add('active');
    });
});

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    updateDateTime();
    setInterval(updateDateTime, 60000);
    fetchStudentData();
});
