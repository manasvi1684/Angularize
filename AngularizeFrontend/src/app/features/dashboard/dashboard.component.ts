import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterLink } from '@angular/router';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [CommonModule, RouterLink],
  template: `
    <div class="header">
      <h1>Welcome to Angularize</h1>
      <p>Your AI-powered Angular development studio.</p>
    </div>
    
    <div class="grid">
      <div class="card action-card">
        <h2>🚀 New Project</h2>
        <p>Generate a complete Angular 18+ application from a text prompt.</p>
        <a routerLink="/generate" class="btn primary">Start Generation</a>
      </div>
      
      <div class="card info-card">
        <h2>🛠️ Status</h2>
        <div class="status-item">
          <span class="dot online"></span> Backend Online
        </div>
        <div class="status-item">
          <span class="dot online"></span> AI Model Ready
        </div>
      </div>
    </div>
  `,
  styles: [`
    .header { margin-bottom: 3rem; }
    h1 { font-size: 2.5rem; margin: 0 0 0.5rem 0; }
    p { color: var(--text-secondary); font-size: 1.1rem; margin: 0; }
    
    .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 1.5rem; }
    
    .action-card {
      display: flex;
      flex-direction: column;
      align-items: flex-start;
      gap: 1rem;
      
      h2 { margin: 0; }
      p { margin: 0; color: var(--text-secondary); }
    }
    
    .status-item {
      display: flex;
      align-items: center;
      gap: 0.5rem;
      margin-top: 1rem;
      color: var(--text-secondary);
    }
    
    .dot { width: 8px; height: 8px; border-radius: 50%; }
    .dot.online { background-color: var(--success-color); box-shadow: 0 0 8px var(--success-color); }
  `]
})
export class DashboardComponent { }
