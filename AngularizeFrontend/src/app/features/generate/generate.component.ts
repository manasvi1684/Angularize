// src/app/features/generate/generate.component.ts
import { Component, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ApiService } from '../../core/services/api.service';

@Component({
  selector: 'app-generate',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <div class="container">
      <h1>Generate Application</h1>

      <div class="card form-card">
        <div class="input-group">
          <label>Project Name</label>
          <input type="text" [(ngModel)]="projectName" placeholder="my-awesome-app">
        </div>

        <div class="input-group">
          <label>Prompt</label>
          <textarea [(ngModel)]="prompt" rows="6" placeholder="Describe your application..."></textarea>
        </div>

        <div class="actions">
          <button class="btn primary"
                  (click)="generate()"
                  [disabled]="loading() || !projectName || !prompt">
            {{ loading() ? 'Generating...' : 'Generate Application' }}
          </button>
        </div>

        <div *ngIf="error()" class="error-msg">
          {{ error() }}
        </div>
      </div>

      <div *ngIf="result()" class="card result-card">
        <h2>✅ Generation Complete!</h2>
        <p>Project created at: <code>{{ result()?.project_path }}</code></p>
        <div style="margin-top:1rem">
          <button class="btn secondary" (click)="runApp()">Run Application</button>
        </div>
      </div>
    </div>
  `,
  styles: [`
    .container { max-width: 800px; margin: 0 auto; }
    h1 { margin-bottom: 2rem; }
    .form-card { margin-bottom: 2rem; }
    .actions { display: flex; justify-content: flex-end; }
    .error-msg { margin-top: 1rem; color: var(--error-color); }
    .result-card { border-color: var(--success-color); margin-top: 2rem; }
    code { background: rgba(0,0,0,0.08); padding: 0.2rem 0.4rem; border-radius: 4px; }
  `]
})
export class GenerateComponent {
  private api = inject(ApiService);

  projectName = '';
  prompt = '';

  loading = signal(false);
  error = signal<string | null>(null);
  result = signal<any>(null);

  generate() {
    if (!this.projectName || !this.prompt) return;
    this.loading.set(true);
    this.error.set(null);

    this.api.generateProject({
      project_name: this.projectName,
      prompt: this.prompt,
      run_install: false,
      run_tsc: false
    }).subscribe({
      next: (res) => {
        this.result.set(res);
        this.loading.set(false);
      },
      error: (err) => {
        this.error.set(err?.error?.detail || 'Something went wrong.');
        this.loading.set(false);
      }
    });
  }

  runApp() {
    const data = this.result();
    if (!data) return;
    this.api.runProject({ project_path: data.project_path }).subscribe({
      next: (res) => console.log('Run result', res),
      error: (err) => console.error('Run error', err)
    });
  }
}
