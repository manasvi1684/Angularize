import { Component } from '@angular/core';
import { RouterOutlet, RouterLink, RouterLinkActive } from '@angular/router';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [RouterOutlet, RouterLink, RouterLinkActive, CommonModule],
  template: `
    <div class="layout">
      <nav class="sidebar">
        <div class="brand">
          <span class="logo">⚡</span> Angularize
        </div>
        <div class="menu">
          <a routerLink="/dashboard" routerLinkActive="active" class="menu-item">Dashboard</a>
          <a routerLink="/generate" routerLinkActive="active" class="menu-item">Generate App</a>
        </div>
      </nav>
      <main class="content">
        <router-outlet></router-outlet>
      </main>
    </div>
  `,
  styles: [`
    .layout { display: flex; height: 100vh; }
    .sidebar {
      width: 250px;
      background-color: var(--sidebar-bg);
      border-right: 1px solid var(--border-color);
      padding: 1.5rem;
      display: flex;
      flex-direction: column;
    }
    .brand {
      font-size: 1.25rem;
      font-weight: 700;
      margin-bottom: 2rem;
      display: flex;
      align-items: center;
      gap: 0.5rem;
      color: var(--text-primary);
    }
    .logo { color: var(--accent-color); }
    .menu { display: flex; flex-direction: column; gap: 0.5rem; }
    .menu-item {
      padding: 0.75rem 1rem;
      border-radius: 6px;
      color: var(--text-secondary);
      text-decoration: none;
      transition: all 0.2s;
      
      &:hover { background-color: rgba(255,255,255,0.05); color: var(--text-primary); }
      &.active { background-color: rgba(88, 166, 255, 0.1); color: var(--accent-color); }
    }
    .content { flex: 1; padding: 2rem; overflow-y: auto; }
  `]
})
export class AppComponent { }
