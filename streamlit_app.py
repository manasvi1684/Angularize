import streamlit as st
import requests
import os
import json

# Backend API URL
API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="AngularForge AI Studio",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ Angularize AI Studio")
st.markdown("Generate and maintain Angular applications with the power of LLMs.")

# Tabs for different functionalities
tab1, tab2 = st.tabs(["🚀 Generate App", "🛠️ Patch App"])

with tab1:
    st.header("Generate New Application")
    
    col1, col2 = st.columns(2)
    
    with col1:
        project_name = st.text_input("Project Name", placeholder="my-awesome-app")
    
    with col2:
        # Optional: Add template selection later
        st.info("Generating with Angular 17+ Standalone Components & Premium UI")
        auto_run = st.checkbox("Run immediately after generation", value=True)

    prompt = st.text_area("Prompt", height=150, placeholder="Describe your application... e.g., 'A task management dashboard with a dark theme, sidebar navigation, and a kanban board.'")
    
    if st.button("Generate Application", type="primary"):
        if not project_name or not prompt:
            st.error("Please provide both a project name and a prompt.")
        else:
            with st.spinner(f"Generating '{project_name}'... This may take a minute (npm install)..."):
                try:
                    payload = {
                        "project_name": project_name,
                        "prompt": prompt
                    }
                    response = requests.post(f"{API_URL}/generate", json=payload)
                    
                    if response.status_code == 200:
                        result = response.json()
                        st.session_state['last_generated_project'] = {
                            "name": project_name,
                            "path": result.get("path"),
                            "result": result
                        }
                        st.success(f"Successfully generated '{project_name}'!")
                        st.balloons()
                        
                        if auto_run:
                             with st.spinner(f"Starting {project_name}..."):
                                try:
                                    run_payload = {"project_path": result.get("path")}
                                    run_response = requests.post(f"{API_URL}/run_app", json=run_payload)
                                    
                                    if run_response.status_code == 200:
                                        run_result = run_response.json()
                                        if run_result.get("success"):
                                            app_url = run_result.get("url")
                                            st.session_state['running_app_url'] = app_url
                                            st.success(f"App running at: {app_url}")
                                            st.markdown(f"### [Open App]({app_url})")
                                        else:
                                            st.error(f"Failed to start app: {run_result.get('error')}")
                                    else:
                                        st.error(f"Failed to start app: {run_response.text}")
                                except Exception as e:
                                    st.error(f"Error starting app: {str(e)}")
                                    
                    else:
                        st.error(f"Generation failed: {response.text}")
                except requests.exceptions.ConnectionError:
                    st.error("Could not connect to backend. Is `run.py` running?")
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")

    # Display result from session state if available
    if 'last_generated_project' in st.session_state:
        project_data = st.session_state['last_generated_project']
        st.markdown("---")
        st.subheader(f"Project: {project_data['name']}")
        st.markdown(f"**Location:** `{project_data['path']}`")
        
        with st.expander("View Generation Details"):
            st.code(json.dumps(project_data['result'], indent=2), language="json")
            
        if 'running_app_url' in st.session_state:
             st.success(f"App is running at: {st.session_state['running_app_url']}")
             st.markdown(f"### [Open App]({st.session_state['running_app_url']})")
        
        # Manual Run Button (if not already running or to restart)
        if st.button(f"Run {project_data['name']}", key="manual_run_btn"):
             with st.spinner(f"Starting {project_data['name']}..."):
                try:
                    run_payload = {"project_path": project_data['path']}
                    run_response = requests.post(f"{API_URL}/run_app", json=run_payload)
                    
                    if run_response.status_code == 200:
                        run_result = run_response.json()
                        if run_result.get("success"):
                            app_url = run_result.get("url")
                            st.session_state['running_app_url'] = app_url
                            st.success(f"App running at: {app_url}")
                            st.markdown(f"### [Open App]({app_url})")
                        else:
                            st.error(f"Failed to start app: {run_result.get('error')}")
                    else:
                        st.error(f"Failed to start app: {run_response.text}")
                except Exception as e:
                    st.error(f"Error starting app: {str(e)}")

with tab2:
    st.header("Patch Existing Application")
    
    project_path = st.text_input("Project Path (Absolute)", placeholder="/Users/username/Desktop/Angularize/my-app")
    patch_instructions = st.text_area("Instructions", height=150, placeholder="e.g., 'Add a logout button to the sidebar' or 'Fix the color of the header'")
    
    if st.button("Apply Patch", type="primary"):
        if not project_path or not patch_instructions:
            st.error("Please provide both the project path and instructions.")
        else:
            with st.spinner("Applying patch..."):
                try:
                    payload = {
                        "project_path": project_path,
                        "instructions": patch_instructions
                    }
                    response = requests.post(f"{API_URL}/patch", json=payload)
                    
                    if response.status_code == 200:
                        result = response.json()
                        st.success("Patch applied successfully!")
                        st.code(json.dumps(result, indent=2), language="json")
                    else:
                        st.error(f"Patch failed: {response.text}")
                except requests.exceptions.ConnectionError:
                    st.error("Could not connect to backend. Is `run.py` running?")
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")

# Sidebar info
with st.sidebar:
    st.image("https://angular.io/assets/images/logos/angular/angular.svg", width=100)
    st.markdown("### AngularForge Status")
    try:
        # Simple health check (assuming root endpoint returns 404 but confirms connection)
        requests.get(API_URL) 
        st.success("Backend Online")
    except:
        st.error("Backend Offline")
        
    st.markdown("---")
    st.markdown("### Features")
    st.markdown("- Angular 17+ Standalone")
    st.markdown("- Premium UI Defaults")
    st.markdown("- Auto-Polyfills")
    st.markdown("- JSON Patch Engine")
