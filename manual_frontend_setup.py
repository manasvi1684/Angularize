import os
import json
from backend.project_manager import ProjectManager

def create_manual_frontend():
    project_name = "AngularizeFrontend"
    print(f"🚀 Starting Manual Frontend Setup: {project_name}")

    # --- File Definitions ---

    # 1. package.json
    package_json = {
        "name": "angularize-frontend",
        "version": "0.0.0",
        "scripts": {
            "ng": "ng",
            "start": "ng serve",
            "build": "ng build",
            "watch": "ng build --watch --configuration development",
            "test": "ng test"
        },
        "private": True,
        "dependencies": {
            "@angular/animations": "^18.0.0",
            "@angular/common": "^18.0.0",
            "@angular/compiler": "^18.0.0",
            "@angular/core": "^18.0.0",
            "@angular/forms": "^18.0.0",
            "@angular/platform-browser": "^18.0.0",
            "@angular/platform-browser-dynamic": "^18.0.0",
            "@angular/router": "^18.0.0",
            "rxjs": "~7.8.0",
            "tslib": "^2.3.0",
            "zone.js": "~0.14.3" 
        },
        "devDependencies": {
            "@angular-devkit/build-angular": "^18.0.0",
            "@angular/cli": "^18.0.0",
            "@angular/compiler-cli": "^18.0.0",
            "@types/jasmine": "~5.1.0",
            "jasmine-core": "~5.1.0",
            "karma": "~6.4.0",
            "karma-chrome-launcher": "~3.2.0",
            "karma-coverage": "~2.2.0",
            "karma-jasmine": "~5.1.0",
            "karma-jasmine-html-reporter": "~2.1.0",
            "typescript": "~5.4.0"
        }
    }

    # 2. angular.json
    angular_json = {
        "$schema": "./node_modules/@angular/cli/lib/config/schema.json",
        "version": 1,
        "newProjectRoot": "projects",
        "projects": {
            "angularize-frontend": {
                "projectType": "application",
                "schematics": {
                    "@schematics/angular:component": {
                        "style": "scss",
                        "standalone": True
                    }
                },
                "root": "",
                "sourceRoot": "src",
                "prefix": "app",
                "architect": {
                    "build": {
                        "builder": "@angular-devkit/build-angular:application",
                        "options": {
                            "outputPath": "dist/angularize-frontend",
                            "index": "src/index.html",
                            "browser": "src/main.ts",
                            "polyfills": ["zone.js"],
                            "tsConfig": "tsconfig.app.json",
                            "inlineStyleLanguage": "scss",
                            "assets": ["src/favicon.ico", "src/assets"],
                            "styles": ["src/styles.scss"],
                            "scripts": []
                        },
                        "configurations": {
                            "production": {
                                "budgets": [
                                    {"type": "initial", "maximumWarning": "500kb", "maximumError": "1mb"},
                                    {"type": "anyComponentStyle", "maximumWarning": "2kb", "maximumError": "4kb"}
                                ],
                                "outputHashing": "all"
                            },
                            "development": {
                                "optimization": False,
                                "extractLicenses": False,
                                "sourceMap": True
                            }
                        },
                        "defaultConfiguration": "production"
                    },
                    "serve": {
                        "builder": "@angular-devkit/build-angular:dev-server",
                        "configurations": {
                            "production": {"buildTarget": "angularize-frontend:build:production"},
                            "development": {"buildTarget": "angularize-frontend:build:development"}
                        },
                        "defaultConfiguration": "development"
                    }
                }
            }
        }
    }

    # 3. tsconfig.json
    tsconfig_json = {
        "compileOnSave": False,
        "compilerOptions": {
            "outDir": "./dist/out-tsc",
            "forceConsistentCasingInFileNames": True,
            "strict": True,
            "noImplicitOverride": True,
            "noPropertyAccessFromIndexSignature": True,
            "noImplicitReturns": True,
            "noFallthroughCasesInSwitch": True,
            "skipLibCheck": True,
            "esModuleInterop": True,
            "sourceMap": True,
            "declaration": False,
            "downlevelIteration": True,
            "experimentalDecorators": True,
            "moduleResolution": "bundler",
            "importHelpers": True,
            "target": "ES2022",
            "module": "ES2022",
            "useDefineForClassFields": False,
            "lib": ["ES2022", "dom", "dom.iterable"]
        },
        "angularCompilerOptions": {
            "enableI18nLegacyMessageIdFormat": False,
            "strictInjectionParameters": True,
            "strictInputAccessModifiers": True,
            "strictTemplates": True
        }
    }

    # 4. tsconfig.app.json
    tsconfig_app_json = {
        "extends": "./tsconfig.json",
        "compilerOptions": {
            "outDir": "./dist/out-tsc",
            "types": []
        },
        "files": ["src/main.ts"],
        "include": ["src/**/*.d.ts"]
    }

    # 5. src/index.html
    index_html = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Angularize AI Studio</title>
  <base href="/">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link rel="icon" type="image/x-icon" href="favicon.ico">
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
</head>
<body class="dark-theme">
  <app-root></app-root>
</body>
</html>"""

    # 6. src/styles.scss
    styles_scss = """
/* Global Styles & Variables */
:root {
  --bg-color: #0f1115;
  --sidebar-bg: #161b22;
  --card-bg: #1c2128;
  --text-primary: #ffffff;
  --text-secondary: #8b949e;
  --accent-color: #58a6ff;
  --accent-hover: #79c0ff;
  --border-color: #30363d;
  --success-color: #2ea043;
  --error-color: #da3633;
}

body {
  margin: 0;
  font-family: 'Inter', sans-serif;
  background-color: var(--bg-color);
  color: var(--text-primary);
  height: 100vh;
  overflow: hidden;
}

* {
  box-sizing: border-box;
}

/* Utilities */
.btn {
  padding: 0.75rem 1.5rem;
  border-radius: 6px;
  border: none;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s;
  
  &.primary {
    background-color: var(--accent-color);
    color: #000;
    &:hover { background-color: var(--accent-hover); }
  }
  
  &.secondary {
    background-color: var(--border-color);
    color: var(--text-primary);
    &:hover { background-color: #484f58; }
  }

  &:disabled {
    opacity: 0.6;
    cursor: not-allowed;
  }
}

.input-group {
  margin-bottom: 1.5rem;
  
  label {
    display: block;
    margin-bottom: 0.5rem;
    color: var(--text-secondary);
    font-size: 0.9rem;
  }
  
  input, textarea {
    width: 100%;
    padding: 0.75rem;
    background-color: #0d1117;
    border: 1px solid var(--border-color);
    border-radius: 6px;
    color: var(--text-primary);
    font-family: inherit;
    
    &:focus {
      outline: none;
      border-color: var(--accent-color);
    }
  }
}

.card {
  background-color: var(--card-bg);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  padding: 1.5rem;
}
"""

    # 7. src/main.ts
    main_ts = """import { bootstrapApplication } from '@angular/platform-browser';
import { appConfig } from './app/app.config';
import { AppComponent } from './app/app.component';

bootstrapApplication(AppComponent, appConfig)
  .catch((err) => console.error(err));
"""

    # 8. src/app/app.config.ts
    app_config_ts = """import { ApplicationConfig, provideZoneChangeDetection } from '@angular/core';
import { provideRouter } from '@angular/router';
import { provideHttpClient } from '@angular/common/http';
import { provideAnimations } from '@angular/platform-browser/animations';

import { routes } from './app.routes';

export const appConfig: ApplicationConfig = {
  providers: [
    provideZoneChangeDetection({ eventCoalescing: true }),
    provideRouter(routes),
    provideHttpClient(),
    provideAnimations()
  ]
};
"""

    # 9. src/app/app.routes.ts
    app_routes_ts = """import { Routes } from '@angular/router';
import { DashboardComponent } from './features/dashboard/dashboard.component';
import { GenerateComponent } from './features/generate/generate.component';

export const routes: Routes = [
    { path: '', redirectTo: 'dashboard', pathMatch: 'full' },
    { path: 'dashboard', component: DashboardComponent },
    { path: 'generate', component: GenerateComponent }
];
"""

    # 10. src/app/app.component.ts
    app_component_ts = """import { Component } from '@angular/core';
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
"""

    # 11. src/app/core/services/api.service.ts
    api_service_ts = """import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class ApiService {
  private http = inject(HttpClient);
  private apiUrl = 'http://localhost:8000';

  generateProject(payload: { project_name: string, prompt: string }): Observable<any> {
    return this.http.post(`${this.apiUrl}/generate`, payload);
  }

  runProject(payload: { project_path: string }): Observable<any> {
    return this.http.post(`${this.apiUrl}/run_app`, payload);
  }
}
"""

    # 12. src/app/features/dashboard/dashboard.component.ts
    dashboard_component_ts = """import { Component } from '@angular/core';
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
"""

    # 13. src/app/features/generate/generate.component.ts
    generate_component_ts = """import { Component, inject, signal } from '@angular/core';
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
          <button class="btn primary" (click)="generate()" [disabled]="loading() || !projectName || !prompt">
            {{ loading() ? 'Generating...' : 'Generate Application' }}
          </button>
        </div>
        
        <div *ngIf="error()" class="error-msg">
          {{ error() }}
        </div>
      </div>
      
      <div *ngIf="result()" class="card result-card">
        <h2>✅ Generation Complete!</h2>
        <p>Project created at: <code>{{ result()?.path }}</code></p>
        <button class="btn secondary" (click)="runApp()">Run Application</button>
      </div>
    </div>
  `,
  styles: [`
    .container { max-width: 800px; margin: 0 auto; }
    h1 { margin-bottom: 2rem; }
    .form-card { margin-bottom: 2rem; }
    .actions { display: flex; justify-content: flex-end; }
    .error-msg { margin-top: 1rem; color: var(--error-color); }
    .result-card { border-color: var(--success-color); }
    code { background: rgba(0,0,0,0.3); padding: 0.2rem 0.4rem; border-radius: 4px; }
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
    this.loading.set(true);
    this.error.set(null);
    this.result.set(null);
    
    this.api.generateProject({ project_name: this.projectName, prompt: this.prompt })
      .subscribe({
        next: (res) => {
          this.loading.set(false);
          if (res.status === 'success') {
            this.result.set(res);
          } else {
            this.error.set(res.errors ? JSON.stringify(res.errors) : 'Unknown error');
          }
        },
        error: (err) => {
          this.loading.set(false);
          this.error.set(err.message);
        }
      });
  }

  runApp() {
    if (!this.result()) return;
    this.api.runProject({ project_path: this.result().path }).subscribe();
  }
}
"""

    # --- Structure Definition ---
    files = [
        {"path": "package.json", "content": json.dumps(package_json, indent=2)},
        {"path": "angular.json", "content": json.dumps(angular_json, indent=2)},
        {"path": "tsconfig.json", "content": json.dumps(tsconfig_json, indent=2)},
        {"path": "tsconfig.app.json", "content": json.dumps(tsconfig_app_json, indent=2)},
        {"path": "src/index.html", "content": index_html},
        {"path": "src/main.ts", "content": main_ts},
        {"path": "src/styles.scss", "content": styles_scss},
        {"path": "src/app/app.config.ts", "content": app_config_ts},
        {"path": "src/app/app.routes.ts", "content": app_routes_ts},
        {"path": "src/app/app.component.ts", "content": app_component_ts},
        {"path": "src/app/core/services/api.service.ts", "content": api_service_ts},
        {"path": "src/app/features/dashboard/dashboard.component.ts", "content": dashboard_component_ts},
        {"path": "src/app/features/generate/generate.component.ts", "content": generate_component_ts},
    ]

    # --- Execution ---
    pm = ProjectManager(project_name)
    # We use _create_structure directly to bypass any LLM logic
    pm._create_structure(files, write_files=True, run_install=True)
    
    print(f"\n✅ Frontend generated at: {os.path.join(os.getcwd(), project_name)}")
    print("👉 Run 'npm start' in that directory to launch the UI.")

if __name__ == "__main__":
    create_manual_frontend()
