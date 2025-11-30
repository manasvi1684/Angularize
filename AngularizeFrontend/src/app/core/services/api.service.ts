// src/app/core/services/api.service.ts
import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class ApiService {
  private http = inject(HttpClient);
  private apiUrl = 'http://localhost:8000';

  generateProject(payload: {
    project_name: string;
    prompt: string;
    run_install?: boolean;
    run_tsc?: boolean;
  }): Observable<any> {
    // Map the existing frontend payload to the backend's expected shape.
    // The backend expects: { description: string, instructions?: string, frontend_root?: string }
    // We set description := payload.prompt, and include the project_name inside instructions (optional).
    const body = {
      description: payload.prompt ?? '',
      instructions: `project_name: ${payload.project_name ?? ''}`,
      // Optionally include frontend_root if you want to override the default root on the server.
      // For safety we don't include frontend_root from the UI unless you plan to allow it.
      // frontend_root: '/Users/manasvigupta/Desktop/Angularize/frontend-skeleton'
    };

    return this.http.post(`${this.apiUrl}/generate`, body);
  }

  runProject(payload: { project_path: string }): Observable<any> {
    return this.http.post(`${this.apiUrl}/run`, payload);
  }
}
