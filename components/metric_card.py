import streamlit as st 

def render_metric_card (title ,value ,subtitle ="",icon ="",color ="#1B6B4A"):
    st .markdown (f"""
        <div style="
            background-color: white; 
            border-radius: 0.75rem; 
            padding: 1.5rem; 
            box-shadow: 0 1px 3px rgba(0,0,0,0.1);
            border-top: 4px solid {color };
        ">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
                <h4 style="margin: 0; color: #64748b; font-size: 0.875rem; text-transform: uppercase;">{title }</h4>
                <span style="font-size: 1.5rem;">{icon }</span>
            </div>
            <div style="font-size: 2rem; font-weight: 700; color: #1e293b; margin-bottom: 0.25rem;">
                {value }
            </div>
            <div style="font-size: 0.875rem; color: #94a3b8;">
                {subtitle }
            </div>
        </div>
    """,unsafe_allow_html =True )
