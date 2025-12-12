"""
Mediation Path Diagram (Figure 1)

Creates a visualization of the parallel mediation model showing
AI use → Perceptions → Endorsement pathways.

Author: Anfal Rababah
Paper: Analyzing the Gap Between AI Adoption and Advocacy
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

def create_mediation_diagram(save_path=None, dpi=300):
    """
    Create publication-quality mediation path diagram.
    
    Parameters:
    -----------
    save_path : str, optional
        Path to save the figure. If None, displays interactively.
    dpi : int
        Resolution for saved figure (default: 300)
    """
    
    # Create figure
    fig, ax = plt.subplots(1, 1, figsize=(12, 8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 8)
    ax.axis('off')
    
    # Colors
    colors = {
        'predictor': '#2E86AB',      # Blue
        'mediator1': '#F6AE2D',      # Yellow/Gold (student effects)
        'mediator2': '#86BA90',      # Green (work effects)
        'mediator3': '#E94F37',      # Red (efficiency)
        'outcome': '#7B2D8E',        # Purple
        'direct': '#888888',         # Gray
        'arrow': '#333333'           # Dark gray
    }
    
    # Box dimensions
    box_width = 1.8
    box_height = 0.8
    
    # Positions (x, y)
    positions = {
        'X': (1, 4),           # AI Tool Use
        'M1': (5, 6.5),        # Perceived Student Effects
        'M2': (5, 4),          # Teacher Work Effects  
        'M3': (5, 1.5),        # Efficiency Comparisons
        'Y': (9, 4)            # Endorsement Intentions
    }
    
    # Draw boxes
    def draw_box(pos, label, color, fontsize=9):
        x, y = pos
        box = FancyBboxPatch(
            (x - box_width/2, y - box_height/2),
            box_width, box_height,
            boxstyle="round,pad=0.05,rounding_size=0.1",
            facecolor=color,
            edgecolor='black',
            linewidth=2,
            alpha=0.9
        )
        ax.add_patch(box)
        ax.text(x, y, label, ha='center', va='center', 
                fontsize=fontsize, fontweight='bold', color='white',
                wrap=True)
    
    # Draw all boxes
    draw_box(positions['X'], 'AI Tool Use', colors['predictor'], fontsize=11)
    draw_box(positions['M1'], 'Perceived\nStudent Effects', colors['mediator1'])
    draw_box(positions['M2'], 'Teacher\nWork Effects', colors['mediator2'])
    draw_box(positions['M3'], 'Efficiency\nComparisons', colors['mediator3'])
    draw_box(positions['Y'], 'Endorsement\nIntentions', colors['outcome'])
    
    # Arrow parameters
    arrow_style = "Simple, tail_width=0.5, head_width=4, head_length=6"
    
    # Draw arrows with path coefficients
    def draw_arrow(start, end, label, color='black', offset=(0, 0)):
        x1, y1 = start
        x2, y2 = end
        
        # Adjust start/end points to box edges
        if x2 > x1:
            x1 += box_width/2
            x2 -= box_width/2
        else:
            x1 -= box_width/2
            x2 += box_width/2
        
        arrow = FancyArrowPatch(
            (x1, y1), (x2, y2),
            arrowstyle=arrow_style,
            color=color,
            connectionstyle="arc3,rad=0.0",
            linewidth=1.5,
            mutation_scale=1
        )
        ax.add_patch(arrow)
        
        # Add label
        mid_x = (x1 + x2) / 2 + offset[0]
        mid_y = (y1 + y2) / 2 + offset[1]
        ax.text(mid_x, mid_y, label, fontsize=10, ha='center', va='center',
                fontweight='bold', color=color,
                bbox=dict(boxstyle='round,pad=0.2', facecolor='white', 
                         edgecolor='none', alpha=0.8))
    
    # a paths (X → Mediators)
    draw_arrow(positions['X'], positions['M1'], 'a₁ = 0.65***', 
               colors['mediator1'], offset=(-0.3, 0.3))
    draw_arrow(positions['X'], positions['M2'], 'a₂ = 0.31**', 
               colors['mediator2'], offset=(0, 0.3))
    draw_arrow(positions['X'], positions['M3'], 'a₃ = 0.28*', 
               colors['mediator3'], offset=(-0.3, -0.3))
    
    # b paths (Mediators → Y)
    draw_arrow(positions['M1'], positions['Y'], 'b₁ = 0.74***', 
               colors['mediator1'], offset=(0.3, 0.3))
    draw_arrow(positions['M2'], positions['Y'], 'b₂ = 0.41***', 
               colors['mediator2'], offset=(0, 0.3))
    draw_arrow(positions['M3'], positions['Y'], 'b₃ = 0.26**', 
               colors['mediator3'], offset=(0.3, -0.3))
    
    # Direct effect (c' path) - dashed line
    x1, y1 = positions['X']
    x2, y2 = positions['Y']
    ax.annotate('', xy=(x2 - box_width/2, y2), 
                xytext=(x1 + box_width/2, y1),
                arrowprops=dict(arrowstyle='->', color=colors['direct'],
                               linestyle='--', linewidth=2))
    ax.text(5, 3.3, "c' = 0.19 (ns)", fontsize=10, ha='center', va='center',
            fontweight='bold', color=colors['direct'],
            bbox=dict(boxstyle='round,pad=0.2', facecolor='white', 
                     edgecolor='none', alpha=0.8))
    
    # Add indirect effects box
    indirect_text = """Indirect Effects:
Via Student Effects: B = 0.48** (55.1%)
Via Work Effects: B = 0.13** (14.4%)
Via Efficiency: B = 0.07* (8.3%)"""
    
    ax.text(0.5, 1.2, indirect_text, fontsize=9, ha='left', va='top',
            family='monospace',
            bbox=dict(boxstyle='round,pad=0.4', facecolor='#f0f0f0', 
                     edgecolor='black', linewidth=1))
    
    # Add total effect box
    total_text = """Total Effect: B = 0.87***
% Mediated: 77.7%"""
    
    ax.text(7.5, 1.2, total_text, fontsize=10, ha='left', va='top',
            fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.4', facecolor='#e8f4e8', 
                     edgecolor='black', linewidth=1))
    
    # Add note
    ax.text(5, 0.2, 'Note. *p < .10, **p < .05, ***p < .001. N = 189. Standardized coefficients shown.',
            fontsize=8, ha='center', va='center', style='italic', color='#666666')
    
    # Title
    ax.text(5, 7.8, 'Figure 1: Mediation Path Diagram\nAI Use → Perceptions → Endorsement',
            fontsize=12, ha='center', va='center', fontweight='bold')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=dpi, bbox_inches='tight', 
                    facecolor='white', edgecolor='none')
        print(f"Figure saved to {save_path}")
    else:
        plt.show()
    
    plt.close()


if __name__ == "__main__":
    # Generate figure
    create_mediation_diagram(save_path='../outputs/figure1_mediation_diagram.png')
    print("Mediation path diagram created successfully!")
