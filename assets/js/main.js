
const header = document.querySelector('.site-header');
const menuButton = document.querySelector('.menu-toggle');
const menu = document.querySelector('.nav-links');

window.addEventListener('scroll', () => {
  header.classList.toggle('scrolled', window.scrollY > 20);
});

if(menuButton){
  menuButton.addEventListener('click', () => menu.classList.toggle('open'));
}
document.querySelectorAll('.nav-links a').forEach(link => {
  link.addEventListener('click', () => menu.classList.remove('open'));
});
const year = document.getElementById('year');
if(year) year.textContent = new Date().getFullYear();
