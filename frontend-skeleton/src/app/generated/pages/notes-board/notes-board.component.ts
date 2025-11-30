import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

interface Note {
  id: number;
  content: string;
  isEditing: boolean;
}

@Component({
  standalone: true,
  selector: 'app-notes-board',
  templateUrl: './notes-board.component.html',
  styleUrls: ['./notes-board.component.scss'],
  imports: [CommonModule, FormsModule]
})
export class NotesBoardComponent implements OnInit {
  notes: Note[] = [];
  newNoteContent: string = '';
  private nextId: number = 1;

  ngOnInit(): void {
    this.loadNotes();
  }

  addNote(): void {
    if (this.newNoteContent.trim()) {
      const newNote: Note = {
        id: this.nextId++,
        content: this.newNoteContent.trim(),
        isEditing: false
      };
      this.notes.push(newNote);
      this.newNoteContent = '';
      this.saveNotes();
    }
  }

  deleteNote(id: number): void {
    this.notes = this.notes.filter(note => note.id !== id);
    this.saveNotes();
  }

  editNote(note: Note): void {
    note.isEditing = true;
  }

  saveEdit(note: Note, newContent: string): void {
    if (newContent.trim()) {
      note.content = newContent.trim();
      note.isEditing = false;
      this.saveNotes();
    }
  }

  cancelEdit(note: Note): void {
    // Optionally reload original content if needed, but for simplicity, just exit edit mode
    note.isEditing = false;
  }

  private saveNotes(): void {
    localStorage.setItem('notes-board-notes', JSON.stringify(this.notes));
  }

  private loadNotes(): void {
    const savedNotes = localStorage.getItem('notes-board-notes');
    if (savedNotes) {
      this.notes = JSON.parse(savedNotes);
      if (this.notes.length > 0) {
        this.nextId = Math.max(...this.notes.map(note => note.id)) + 1;
      }
    }
  }
}
