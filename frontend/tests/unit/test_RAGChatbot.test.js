import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import RAGChatbot from 'frontend/src/theme/RAGChatbot';
import { enableFetchMocks } from 'jest-fetch-mock';
import { v4 as uuidv4 } from 'uuid';

enableFetchMocks();

// Mock uuidv4 to return a consistent ID for tests
jest.mock('uuid', () => ({
  v4: () => 'mock-session-id',
}));

describe('RAGChatbot', () => {
  beforeEach(() => {
    fetch.resetMocks();
    // Clear localStorage for a clean state in each test
    localStorage.clear();
  });

  test('renders FAB button initially', () => {
    render(<RAGChatbot />);
    const fabButton = screen.getByRole('button', { name: /\+/i });
    expect(fabButton).toBeInTheDocument();
  });

  test('opens chat window when FAB is clicked', () => {
    render(<RAGChatbot />);
    const fabButton = screen.getByRole('button', { name: /\+/i });
    fireEvent.click(fabButton);
    expect(screen.getByText('RAG Chatbot')).toBeInTheDocument();
    expect(screen.getByPlaceholderText('Ask me about Physical AI...')).toBeInTheDocument();
  });

  test('closes chat window when close button is clicked', () => {
    render(<RAGChatbot />);
    const fabButton = screen.getByRole('button', { name: /\+/i });
    fireEvent.click(fabButton);
    const closeButton = screen.getByRole('button', { name: /X/i });
    fireEvent.click(closeButton);
    expect(screen.queryByText('RAG Chatbot')).not.toBeInTheDocument();
  });

  test('sends message and displays bot response', async () => {
    fetch.mockResponseOnce(JSON.stringify({
      answer: 'Hello from bot',
      sources: [],
      session_id: 'mock-session-id',
    }));

    render(<RAGChatbot />);
    fireEvent.click(screen.getByRole('button', { name: /\+/i })); // Open chat

    const inputElement = screen.getByPlaceholderText('Ask me about Physical AI...');
    fireEvent.change(inputElement, { target: { value: 'Hi bot' } });
    fireEvent.click(screen.getByRole('button', { name: /Send/i }));

    expect(screen.getByText('Hi bot')).toBeInTheDocument();
    expect(screen.getByText('Thinking...')).toBeInTheDocument();

    await waitFor(() => {
      expect(screen.getByText('Hello from bot')).toBeInTheDocument();
    });
    expect(fetch).toHaveBeenCalledTimes(1);
    expect(fetch).toHaveBeenCalledWith(
      expect.stringContaining('/api/chat'),
      expect.objectContaining({
        method: 'POST',
        body: JSON.stringify({
          query: 'Hi bot',
          session_id: 'mock-session-id',
          context_text: null,
          chat_history: [{ role: 'user', content: 'Hi bot' }],
        }),
      })
    );
  });

  test('displays sources when provided', async () => {
    fetch.mockResponseOnce(JSON.stringify({
      answer: 'Bot response with sources',
      sources: [{
        header: 'Source 1',
        score: 0.95
      }],
      session_id: 'mock-session-id',
    }));

    render(<RAGChatbot />);
    fireEvent.click(screen.getByRole('button', { name: /\+/i })); // Open chat

    const inputElement = screen.getByPlaceholderText('Ask me about Physical AI...');
    fireEvent.change(inputElement, { target: { value: 'Query with sources' } });
    fireEvent.click(screen.getByRole('button', { name: /Send/i }));

    await waitFor(() => {
      expect(screen.getByText('Source: Source 1 (Score: 0.95)')).toBeInTheDocument();
    });
  });

  test('handles error when sending message', async () => {
    fetch.mockRejectOnce(new Error('API is down'));

    render(<RAGChatbot />);
    fireEvent.click(screen.getByRole('button', { name: /\+/i })); // Open chat

    const inputElement = screen.getByPlaceholderText('Ask me about Physical AI...');
    fireEvent.change(inputElement, { target: { value: 'Test error' } });
    fireEvent.click(screen.getByRole('button', { name: /Send/i }));

    await waitFor(() => {
      expect(screen.getByText(/Sorry, I'm having trouble connecting/i)).toBeInTheDocument();
    });
  });

  test('"Ask about this" feature sends selected text as query and context', async () => {
    fetch.mockResponseOnce(JSON.stringify({
      answer: 'Response to selected text',
      sources: [],
      session_id: 'mock-session-id',
    }));

    render(<RAGChatbot />);

    // Simulate text selection
    const selectedText = "Physical AI concepts";
    const mockSelection = {
      toString: () => selectedText,
      getRangeAt: () => ({
        getBoundingClientRect: () => ({ top: 0, left: 0, bottom: 0, right: 0 }),
      }),
    };
    jest.spyOn(window, 'getSelection').mockReturnValue(mockSelection);

    // Simulate mouse up to trigger the effect
    fireEvent.mouseUp(document.body);

    // Expect chat window to open and message to be sent
    expect(screen.getByText('Physical AI concepts')).toBeInTheDocument();
    await waitFor(() => {
      expect(screen.getByText('Response to selected text')).toBeInTheDocument();
    });

    expect(fetch).toHaveBeenCalledWith(
      expect.stringContaining('/api/chat'),
      expect.objectContaining({
        method: 'POST',
        body: JSON.stringify({
          query: selectedText,
          session_id: 'mock-session-id',
          context_text: selectedText,
          chat_history: [{ role: 'user', content: selectedText }],
        }),
      })
    );
  });

});