# CareerBot Frontend

This is the React-based frontend for the CareerBot AI application. It provides a modern, interactive interface for job searching and career guidance.

## 🚀 Built With

- **React**: Core library for the UI.
- **Vite**: Ultra-fast build tool and development server.
- **Framer Motion**: Powering smooth animations and transitions.
- **Lucide React**: Beautiful, consistent icon set.
- **Axios**: Handling API requests to the Flask backend.

## 🛠️ Development

### Setup
1. Navigate to this directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```

### Configuration
The frontend connects to the backend at `http://localhost:5000` by default. You can modify this in `src/App.jsx` under the `API_URL` constant.

## ✨ UI Features
- **Glassmorphism Design**: Semi-transparent backgrounds and subtle shadows.
- **Responsive Sidebar**: History tracking and chat management.
- **Typing Indicators**: Visual feedback when the AI is "thinking".
- **Dynamic Job Cards**: Beautifully rendered job results integrated within the chat.
