import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

interface Student {
  id: number;
  name: string;
  grade: number;
}

@Component({
  standalone: true,
  selector: 'app-student-list',
  templateUrl: './student-list.component.html',
  styleUrls: ['./student-list.component.scss'],
  imports: [CommonModule, FormsModule]
})
export class StudentListComponent {
  students: Student[] = [
    { id: 1, name: 'Alice Smith', grade: 90 },
    { id: 2, name: 'Bob Johnson', grade: 85 },
    { id: 3, name: 'Charlie Brown', grade: 92 },
    { id: 4, name: 'Diana Prince', grade: 88 },
  ];
  newStudentName: string = '';
  newStudentGrade: number | null = null;
  searchTerm: string = '';
  sortKey: 'name' | 'grade' = 'name';
  sortDirection: 'asc' | 'desc' = 'asc';
  private nextId: number = 5; // Start ID after initial students

  constructor() {}

  private generateId(): number {
    return this.nextId++;
  }

  addStudent(): void {
    if (this.newStudentName.trim() && this.newStudentGrade !== null && this.newStudentGrade >= 0 && this.newStudentGrade <= 100) {
      const newStudent: Student = {
        id: this.generateId(),
        name: this.newStudentName.trim(),
        grade: this.newStudentGrade
      };
      this.students.push(newStudent);
      this.newStudentName = '';
      this.newStudentGrade = null;
    } else {
      alert('Please enter a valid student name and a grade between 0 and 100.');
    }
  }

  removeStudent(id: number): void {
    this.students = this.students.filter(student => student.id !== id);
  }

  setSort(key: 'name' | 'grade'): void {
    if (this.sortKey === key) {
      this.sortDirection = this.sortDirection === 'asc' ? 'desc' : 'asc';
    } else {
      this.sortKey = key;
      this.sortDirection = 'asc'; // Default to 'asc' when changing sort key
    }
  }

  get filteredAndSortedStudents(): Student[] {
    let result = this.students.filter(student =>
      student.name.toLowerCase().includes(this.searchTerm.toLowerCase())
    );

    result.sort((a, b) => {
      let valA: string | number;
      let valB: string | number;

      if (this.sortKey === 'name') {
        valA = a.name.toLowerCase();
        valB = b.name.toLowerCase();
      } else { // sortKey === 'grade'
        valA = a.grade;
        valB = b.grade;
      }

      if (valA < valB) {
        return this.sortDirection === 'asc' ? -1 : 1;
      }
      if (valA > valB) {
        return this.sortDirection === 'asc' ? 1 : -1;
      }
      return 0;
    });

    return result;
  }
}
