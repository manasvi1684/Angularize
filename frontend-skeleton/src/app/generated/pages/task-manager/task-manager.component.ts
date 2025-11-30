import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

interface Task {
  id: number;
  name: string;
  completed: boolean;
  editing: boolean;
}

@Component({
  standalone: true,
  selector: 'app-task-manager',
  templateUrl: './task-manager.component.html',
  styleUrls: ['./task-manager.component.scss'],
  imports: [CommonModule, FormsModule]
})
export class TaskManagerComponent implements OnInit {
  title = 'My Awesome Task List';
  tasks: Task[] = [];
  newTaskName: string = '';
  nextTaskId: number = 1;

  ngOnInit(): void {
    // Load tasks from localStorage or initialize with defaults
    const storedTasks = localStorage.getItem('tasks');
    if (storedTasks) {
      this.tasks = JSON.parse(storedTasks);
      // Ensure nextTaskId is higher than any existing task id
      const maxId = this.tasks.length > 0 ? Math.max(...this.tasks.map(t => t.id)) : 0;
      this.nextTaskId = maxId + 1;
    } else {
      // Initial tasks if none are stored
      this.tasks = [
        { id: 1, name: 'Plan weekly goals', completed: false, editing: false },
        { id: 2, name: 'Review project deadlines', completed: true, editing: false },
        { id: 3, name: 'Learn new Angular features', completed: false, editing: false }
      ];
      this.nextTaskId = 4;
    }
    this.saveTasks(); // Ensure initial state is saved
  }

  addTask(): void {
    if (this.newTaskName.trim()) {
      this.tasks.push({
        id: this.nextTaskId++,
        name: this.newTaskName.trim(),
        completed: false,
        editing: false
      });
      this.newTaskName = '';
      this.saveTasks();
    }
  }

  markAsDone(task: Task): void {
    task.completed = !task.completed;
    this.saveTasks();
  }

  removeTask(id: number): void {
    this.tasks = this.tasks.filter(task => task.id !== id);
    this.saveTasks();
  }

  editTask(task: Task): void {
    task.editing = true;
  }

  saveEditedTask(task: Task, newNameInput: HTMLInputElement): void {
    const newName = newNameInput.value.trim();
    if (newName && task.name !== newName) {
      task.name = newName;
    }
    task.editing = false;
    this.saveTasks();
  }

  // Private method to persist tasks to local storage
  private saveTasks(): void {
    localStorage.setItem('tasks', JSON.stringify(this.tasks));
  }
}
