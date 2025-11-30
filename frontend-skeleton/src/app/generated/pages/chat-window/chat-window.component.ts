import { Component, OnInit, ViewChild, ElementRef, AfterViewChecked } from '@angular/core';
import { CommonModule } from '@angular/common'; // Required for NgIf and NgFor directives
import { FormsModule } from '@angular/forms';   // Required for [(ngModel)]

interface Message {
  text: string;
  sender: 'user' | 'bot';
}

@Component({
  standalone: true,
  selector: 'app-chat-window',
  templateUrl: './chat-window.component.html',
  styleUrls: ['./chat-window.component.scss'],
  imports: [CommonModule, FormsModule] // Declare standalone component dependencies
})
export class ChatWindowComponent implements OnInit, AfterViewChecked {
  @ViewChild('chatFeed') private chatFeedRef!: ElementRef;

  messages: Message[] = [
    { text: 'Hello! How can I help you today?', sender: 'bot' },
    { text: 'I need assistance with a new feature.', sender: 'user' },
    { text: 'Certainly! Please describe the feature you are working on.', sender: 'bot' }
  ];
  newMessage: string = '';

  constructor() { }

  ngOnInit(): void {
    // Component initialization logic can go here
  }

  // AfterViewChecked is used to ensure auto-scroll happens after new messages are rendered
  ngAfterViewChecked(): void {
    this.scrollToBottom();
  }

  /**
   * Sends the current message from the input field.
   */
  sendMessage(): void {
    if (this.newMessage.trim()) {
      this.messages.push({ text: this.newMessage.trim(), sender: 'user' });
      this.newMessage = '';

      // Simulate a bot response after a short delay
      setTimeout(() => {
        this.messages.push({ text: `Bot received: "${this.messages[this.messages.length - 1].text}"`, sender: 'bot' });
      }, 700);
    }
  }

  /**
   * Scrolls the chat feed to the bottom.
   */
  private scrollToBottom(): void {
    try {
      const element = this.chatFeedRef.nativeElement;
      element.scrollTop = element.scrollHeight;
    } catch (err) {
      // Handle cases where element might not be available yet
      console.error('Could not scroll chat feed:', err);
    }
  }
}
