import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule, ReactiveFormsModule } from '@angular/forms';

@Component({
  standalone: true,
  selector: 'app-resume-builder',
  templateUrl: './resume-builder.component.html',
  styleUrls: ['./resume-builder.component.scss'],
  imports: [CommonModule, FormsModule, ReactiveFormsModule]
})
export class ResumeBuilderComponent {
  resumeData: any = {
    personalInfo: { name: '', email: '', phone: '', linkedin: '' },
    summary: '',
    experience: [],
    education: [],
    skills: []
  };

  constructor() { }

  addExperience() {
    this.resumeData.experience.push({ title: '', company: '', duration: '', description: '' });
  }

  addEducation() {
    this.resumeData.education.push({ degree: '', institution: '', duration: '', description: '' });
  }

  addSkill() {
    this.resumeData.skills.push('');
  }

  removeSkill(index: number) {
    this.resumeData.skills.splice(index, 1);
  }

  submitResume() {
    console.log('Generated Resume Data:', this.resumeData);
    alert('Resume data submitted! Check console for details.');
    // In a real app, this would send data to a backend or generate a PDF
  }
}
