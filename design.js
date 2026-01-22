const menuBtn = document.getElementById('menu-btn');
const sidebar = document.getElementById('sidebar');

menuBtn.onclick = () => {
    sidebar.style.display = sidebar.style.display === 'block' ? 'none' : 'block';
};