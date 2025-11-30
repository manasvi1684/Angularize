import { Routes } from '@angular/router';

export const routes: Routes = [

  // KEEP ONLY VALID ROUTES FOR EXISTING PAGES
  {
    path: 'dashboard',
    loadComponent: () =>
      import('./generated/pages/dashboard/dashboard.component')
        .then(m => m.DashboardComponent)
  },

  {
    path: 'invoice',
    loadComponent: () =>
      import('./generated/pages/invoice/invoice.component')
        .then(m => m.InvoiceComponent)
  },

  // 👇 Add future pages here automatically via generator



{
  path: 'task-manager',
  loadComponent: () =>
    import('./generated/pages/task-manager/task-manager.component')
      .then(m => m.TaskManagerComponent)
},


{
  path: 'notes-board',
  loadComponent: () =>
    import('./generated/pages/notes-board/notes-board.component')
      .then(m => m.NotesBoardComponent)
},


{
  path: 'chat-window',
  loadComponent: () =>
    import('./generated/pages/chat-window/chat-window.component')
      .then(m => m.ChatWindowComponent)
},


{
  path: 'resume-builder',
  loadComponent: () =>
    import('./generated/pages/resume-builder/resume-builder.component')
      .then(m => m.ResumeBuilderComponent)
},


{
  path: 'student-list',
  loadComponent: () =>
    import('./generated/pages/student-list/student-list.component')
      .then(m => m.StudentListComponent)
},

]