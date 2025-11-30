import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';

@Component({
  standalone: true,
  selector: 'app-invoice',
  templateUrl: './invoice.component.html',
  styleUrls: ['./invoice.component.scss'],
  imports: [FormsModule, CommonModule]
})
export class InvoiceComponent {
  customerName: string = '';
  amount: number | null = null;
  date: string = ''; // Using string for date input type="date"

  invoices = [
    { id: 1, customerName: 'John Doe', amount: 150.75, date: '2023-01-15' },
    { id: 2, customerName: 'Jane Smith', amount: 300.00, date: '2023-01-20' },
    { id: 3, customerName: 'Bob Johnson', amount: 75.20, date: '2023-01-25' }
  ];

  submitForm() {
    console.log('Invoice submitted:', {
      customerName: this.customerName,
      amount: this.amount,
      date: this.date
    });
    // In a real application, you would typically send this data to a service
    // and then update the invoices array or perform other actions.
    alert('Invoice submitted! Check console for details.');
    // Optional: clear form fields after submission
    this.customerName = '';
    this.amount = null;
    this.date = '';
  }
}
