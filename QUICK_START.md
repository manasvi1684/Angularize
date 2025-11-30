# Angularize - Quick Start Guide

## 🚀 What is Angularize?

Angularize is an AI-powered Angular application generator that creates complete, production-ready Angular 18+ applications from simple text prompts using Google's Gemini LLM.

---

## ✅ Prerequisites

1. **Python 3.8+** installed
2. **Node.js and npm** installed (for running generated Angular apps)
3. **Google Gemini API Key** (free from [Google AI Studio](https://makersuite.google.com/app/apikey))

---

## 🔧 Setup (First Time Only)

### 1. Install Dependencies
```bash
cd /Users/manasvigupta/Desktop/Angularize
pip install -r requirements.txt
```

### 2. Configure API Key
Your `.env` file should already contain:
```
GOOGLE_API_KEY=AIzaSyBLJpe-ItDPU9kVKDgin5jxsBZMcmQA-G0
```

If you need a new key, get it from [Google AI Studio](https://makersuite.google.com/app/apikey).

### 3. Verify Setup
```bash
python test_generation_flow.py
```

You should see:
```
🎉 All tests passed! Your backend is ready to generate Angular apps.
```

---

## 🎯 Usage

### Method 1: Using the Streamlit UI (Recommended)

#### Step 1: Start the Backend
```bash
cd /Users/manasvigupta/Desktop/Angularize
python run.py
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

#### Step 2: Start the Frontend (New Terminal)
```bash
cd /Users/manasvigupta/Desktop/Angularize
streamlit run streamlit_app.py
```

Your browser will open to `http://localhost:8501`

#### Step 3: Generate Your App
1. Enter a **Project Name** (e.g., "my-todo-app")
2. Enter a **Prompt** describing your app:
   ```
   Create a task management app with:
   - A list of tasks
   - Add new task button
   - Mark tasks as complete
   - Delete tasks
   - Dark theme with modern design
   ```
3. Click **"Generate Application"**
4. Wait 2-5 minutes (you'll see progress)
5. Your app will be generated and optionally started

---

### Method 2: Using Python Directly

```python
from backend.agent_integration import AgentIntegration
from backend.project_manager import ProjectManager

# Initialize
agent = AgentIntegration()

# Plan the project
plan = agent.plan_project(
    prompt="Create a simple counter app",
    project_name="my-counter"
)

# Generate code
files = agent.generate_code(plan, "Create a simple counter app")

# Create the project
pm = ProjectManager("my-counter")
pm.create_project_structure(files)

print(f"✅ Project created at: {pm.project_path}")
```

---

## 📝 Example Prompts

### Simple Apps
```
Create a calculator with basic arithmetic operations
```

```
Build a weather dashboard showing current conditions
```

```
Make a quote generator with random quotes and authors
```

### Complex Apps
```
Create an e-commerce product catalog with:
- Product cards with images and prices
- Filter by category
- Search functionality
- Shopping cart
- Responsive design
```

```
Build a blog platform with:
- List of blog posts
- Individual post view
- Comment section
- Author profiles
- Dark/light theme toggle
```

---

## 🏃 Running Your Generated App

After generation:

```bash
cd /Users/manasvigupta/Desktop/Angularize/your-project-name
ng serve
```

Or use the "Run" button in the Streamlit UI.

Your app will be available at `http://localhost:4200`

---

## 🔍 What Gets Generated?

### File Structure
```
your-project-name/
├── src/
│   ├── app/
│   │   ├── app.component.ts      # Root component
│   │   ├── app.component.html    # Root template
│   │   ├── app.component.scss    # Root styles
│   │   ├── app.routes.ts         # Routing config
│   │   ├── app.config.ts         # App configuration
│   │   ├── features/             # Feature components
│   │   ├── core/
│   │   │   ├── services/         # Business logic
│   │   │   └── models/           # TypeScript interfaces
│   │   └── shared/
│   │       └── components/       # Reusable components
│   ├── index.html                # HTML entry point
│   ├── main.ts                   # Bootstrap file
│   ├── styles.scss               # Global styles
│   └── polyfills.ts              # Browser polyfills
├── angular.json                  # Angular CLI config
├── package.json                  # Dependencies
├── tsconfig.json                 # TypeScript config
└── tsconfig.app.json             # App TypeScript config
```

### Technologies Used
- **Angular 18+** with standalone components
- **TypeScript** with strict mode
- **SCSS** for styling
- **RxJS** for reactive programming
- **Angular Router** for navigation

---

## ⚡ Tips for Best Results

### 1. Be Specific
❌ Bad: "Create a website"
✅ Good: "Create a portfolio website with a hero section, project gallery, and contact form"

### 2. Describe Features
Include what functionality you want:
- "Add new item button"
- "Filter by category"
- "Dark theme"
- "Responsive design"

### 3. Mention UI Elements
- "Card layout"
- "Sidebar navigation"
- "Modal dialogs"
- "Form validation"

### 4. Specify Data
- "List of products with name, price, and image"
- "User profile with avatar and bio"
- "Chart showing sales data"

---

## 🐛 Troubleshooting

### Backend Won't Start
```bash
# Check if port 8000 is in use
lsof -i :8000

# Kill the process if needed
kill -9 <PID>
```

### Frontend Won't Start
```bash
# Check if port 8501 is in use
lsof -i :8501

# Try a different port
streamlit run streamlit_app.py --server.port 8502
```

### API Key Error
```bash
# Verify API key is loaded
python -c "from backend.agent_integration import AgentIntegration; print(AgentIntegration().api_key)"
```

### Generation Fails
1. Check the terminal logs for errors
2. Run the test suite: `python test_generation_flow.py`
3. Try a simpler prompt first
4. Check your API key quota at Google AI Studio

### Generated App Won't Run
```bash
cd your-project-name

# Reinstall dependencies
rm -rf node_modules package-lock.json
npm install --legacy-peer-deps

# Try running again
ng serve
```

---

## 📊 Performance

- **Planning**: 5-10 seconds
- **Code Generation**: 1-3 minutes (depends on number of files)
- **Validation**: 10-30 seconds
- **npm install**: 30-60 seconds
- **Total**: 2-5 minutes for a complete app

---

## 🎓 Learning Resources

### Understanding the Code
The generated apps follow Angular best practices:
- [Angular Documentation](https://angular.io/docs)
- [Standalone Components Guide](https://angular.io/guide/standalone-components)
- [Angular Signals](https://angular.io/guide/signals)

### Customizing Generated Apps
After generation, you can:
1. Add new components with Angular CLI
2. Modify styles in `.scss` files
3. Add new services for business logic
4. Update routing in `app.routes.ts`
5. Install additional packages with npm

---

## 🔄 Next Steps After Generation

1. **Review the Code**: Open the project in your favorite IDE
2. **Customize**: Modify colors, fonts, layouts
3. **Add Features**: Use Angular CLI to generate new components
4. **Add Backend**: Integrate with a real API
5. **Deploy**: Build and deploy to production

### Build for Production
```bash
cd your-project-name
ng build --configuration production
```

### Deploy Options
- **Netlify**: Drag and drop the `dist/` folder
- **Vercel**: Connect your GitHub repo
- **Firebase Hosting**: `firebase deploy`
- **GitHub Pages**: Use angular-cli-ghpages

---

## 💡 Pro Tips

1. **Start Simple**: Generate a basic version first, then use the "Patch" feature to add more
2. **Iterate**: Use the patch endpoint to modify existing apps
3. **Learn from Output**: Study the generated code to learn Angular patterns
4. **Combine with CLI**: Use `ng generate component` to add features
5. **Version Control**: Initialize git repo before generating to track changes

---

## 📞 Need Help?

If you encounter issues:
1. Check `FIXES_APPLIED.md` for detailed technical information
2. Run the test suite to verify system health
3. Review terminal logs for error messages
4. Check the generated file structure for completeness

---

## ✨ Features

✅ **Fully Functional Apps**: Not just templates, complete working applications
✅ **Modern Angular**: Uses latest Angular 18+ standalone components
✅ **Best Practices**: Follows Angular style guide and conventions
✅ **Type Safety**: Full TypeScript with proper typing
✅ **Responsive**: Mobile-first design approach
✅ **Validated**: Automatic validation and error fixing
✅ **Production Ready**: Optimized and ready to deploy

---

Happy Generating! 🎉
