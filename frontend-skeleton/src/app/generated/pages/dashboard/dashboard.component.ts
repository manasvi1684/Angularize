import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterLink } from '@angular/router';

@Component({
  standalone: true,
  selector: 'app-dashboard',
  templateUrl: './dashboard.component.html',
  styleUrls: ['./dashboard.component.scss'],
  imports: [CommonModule, RouterLink]
})
export class DashboardComponent {
  resumes = [
    { id: 1, name: 'Professional Resume - John Doe', lastModified: new Date(2023, 10, 15, 14, 30) },
    { id: 2, name: 'Technical Resume - Jane Smith', lastModified: new Date(2024, 0, 2, 9, 0) },
    { id: 3, name: 'Creative Portfolio - Alex Johnson', lastModified: new Date(2024, 1, 20, 11, 45) }
  ];

  createNewResume(): void {
    console.log('Action: Navigate to new resume editor');
    // In a real application, this would use Angular Router:
    // this.router.navigate(['/resume-editor', 'new']);
    alert('Feature coming soon: Create New Resume!');
  }

  editResume(id: number): void {
    console.log(`Action: Navigate to edit resume ${id}`);
    // In a real application, this would use Angular Router:
    // this.router.navigate(['/resume-editor', id]);
    alert(`Feature coming soon: Edit Resume ${id}!`);
  }
}
