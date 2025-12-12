"""
Effect Decomposition Bar Chart (Figure 2)

Creates a bar chart showing the decomposition of AI total effects
on endorsement intentions through different mediation pathways.

Author: Anfal Rababah
Paper: Analyzing the Gap Between AI Adoption and Advocacy
"""

import matplotlib.pyplot as plt
import numpy as np

def create_effect_decomposition(save_path=None, dpi=300):
    """
    Create publication-quality effect decomposition bar chart.
    
    Parameters:
    -----------
    save_path : str, optional
        Path to save the figure. If None, displays interactively.
    dpi : int
        Resolution for saved figure (default: 300)
    """
    
    # Data from paper
    pathways = ['Perceived\nStudent Effects', 'Teacher\nWork Effects', 
                'Efficiency\nComparisons', 'Direct\nEffect']
    effects = [0.48, 0.13, 0.07, 0.19]
    percentages = [55.1, 14.4, 8.3, 22.3]
    significance = ['**', '**', '*', 'ns']
    
    # Colors
    colors = ['#4CAF50', '#4CAF50', '#FFA726', '#9E9E9E']  # Green, Green, Orange, Gray
    
    # Create figure
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Bar positions
    x = np.arange(len(pathways))
    width = 0.6
    
    # Create bars
    bars = ax.bar(x, effects, width, color=colors, edgecolor='black', linewidth=1.5)
    
    # Add percentage labels on bars
    for i, (bar, pct, sig) in enumerate(zip(bars, percentages, significance)):
        height = bar.get_height()
        
        # Significance marker above bar
        ax.text(bar.get_x() + bar.get_width()/2, height + 0.02,
                sig, ha='center', va='bottom', fontsize=12, 
                fontweight='bold', color='#d32f2f' if sig != 'ns' else '#666666')
        
        # Percentage inside bar
        ax.text(bar.get_x() + bar.get_width()/2, height/2,
                f'{pct:.1f}%', ha='center', va='center', fontsize=11,
                fontweight='bold', color='white')
        
        # Effect size below bar label
        ax.text(bar.get_x() + bar.get_width()/2, -0.03,
                f'B = {effects[i]:.2f}', ha='center', va='top', fontsize=9,
                color='#333333')
    
    # Add horizontal line for total effect
    ax.axhline(y=0.87, color='#1565C0', linestyle='--', linewidth=2, 
               label='Total Effect = 0.87***')
    
    # Add shaded region showing 77.7% mediated
    ax.axhspan(0, 0.68, alpha=0.1, color='#4CAF50', 
               label='77.7% Mediated')
    
    # Customize axes
    ax.set_ylabel('Effect Size (B)', fontsize=12, fontweight='bold')
    ax.set_xlabel('Pathway', fontsize=12, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(pathways, fontsize=10)
    ax.set_ylim(-0.05, 0.65)
    
    # Add percentage reference lines
    ax.axhline(y=0.5, color='#e0e0e0', linestyle=':', linewidth=1, alpha=0.5)
    ax.text(3.5, 0.51, '55.1%', fontsize=8, color='#666666', 
            ha='left', va='bottom', alpha=0.7)
    
    # Title and subtitle
    ax.set_title('Decomposition of AI Total Effects on Endorsement Intentions',
                fontsize=14, fontweight='bold', pad=20)
    ax.text(1.5, 0.60, '(Total Effect = 0.87, 77.7% Mediated)',
            fontsize=11, ha='center', color='#666666')
    
    # Legend
    ax.legend(loc='upper right', fontsize=10, framealpha=0.9)
    
    # Add note
    ax.text(0.5, -0.12, 'Note. *p < .10, **p < .05. N = 189. Green bars indicate significant indirect effects.',
            transform=ax.transAxes, fontsize=9, style='italic', color='#666666',
            ha='center')
    
    # Grid
    ax.yaxis.grid(True, linestyle='--', alpha=0.3)
    ax.set_axisbelow(True)
    
    # Spine styling
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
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
    create_effect_decomposition(save_path='../outputs/figure2_effect_decomposition.png')
    print("Effect decomposition chart created successfully!")
