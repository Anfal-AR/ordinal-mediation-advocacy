"""
Barrier-Specific Effects Comparison (Figure 4)

Creates a grouped bar chart showing barrier-specific effects on endorsement
intentions, decomposed into direct and indirect pathways.

Author: Anfal Rababah
Paper: Analyzing the Gap Between AI Adoption and Advocacy
"""

import matplotlib.pyplot as plt
import numpy as np

def create_barrier_effects_comparison(save_path=None, dpi=300):
    """
    Create publication-quality barrier effects comparison chart.
    
    Parameters:
    -----------
    save_path : str, optional
        Path to save the figure. If None, displays interactively.
    dpi : int
        Resolution for saved figure (default: 300)
    """
    
    # Data from paper (Table 3)
    barriers = ['Cost', 'Availability', 'Skill', 'Language']
    
    # Effect sizes
    indirect_student = [-0.02, 0.16, 0.08, 0.04]
    indirect_work = [0.01, 0.07, 0.01, 0.09]
    indirect_efficiency = [0.00, 0.06, 0.03, 0.05]
    direct = [0.03, -0.07, -0.04, 0.12]
    total = [0.03, 0.22, 0.08, 0.30]
    
    # Significance markers
    total_sig = ['ns', '**', 'ns', '**']
    
    # Create figure
    fig, ax = plt.subplots(figsize=(12, 7))
    
    # Bar positions
    x = np.arange(len(barriers))
    width = 0.15
    
    # Create grouped bars
    bars1 = ax.bar(x - 2*width, indirect_student, width, 
                   label='Indirect: Student Effects', color='#F6AE2D', 
                   edgecolor='black', linewidth=0.8)
    bars2 = ax.bar(x - width, indirect_work, width, 
                   label='Indirect: Work Effects', color='#86BA90', 
                   edgecolor='black', linewidth=0.8)
    bars3 = ax.bar(x, indirect_efficiency, width, 
                   label='Indirect: Efficiency', color='#E94F37', 
                   edgecolor='black', linewidth=0.8)
    bars4 = ax.bar(x + width, direct, width, 
                   label='Direct Effect', color='#5C6BC0', 
                   edgecolor='black', linewidth=0.8)
    bars5 = ax.bar(x + 2*width, total, width, 
                   label='Total Effect', color='#37474F', 
                   edgecolor='black', linewidth=1.5)
    
    # Add significance markers for total effects
    for i, (bar, sig) in enumerate(zip(bars5, total_sig)):
        height = bar.get_height()
        y_offset = 0.02 if height >= 0 else -0.04
        color = '#d32f2f' if sig != 'ns' else '#666666'
        ax.text(bar.get_x() + bar.get_width()/2, height + y_offset,
                sig, ha='center', va='bottom' if height >= 0 else 'top',
                fontsize=11, fontweight='bold', color=color)
    
    # Add reference lines
    ax.axhline(y=0, color='black', linestyle='-', linewidth=0.8)
    ax.axhline(y=0.15, color='#e0e0e0', linestyle='--', linewidth=1, alpha=0.5)
    ax.axhline(y=-0.05, color='#e0e0e0', linestyle='--', linewidth=1, alpha=0.5)
    
    # Annotations for paradoxical effects
    ax.annotate('Paradoxical\npositive effect', 
                xy=(1 + 2*width, 0.22), xytext=(1.8, 0.28),
                fontsize=9, ha='center',
                arrowprops=dict(arrowstyle='->', color='#333333', lw=1),
                bbox=dict(boxstyle='round,pad=0.3', facecolor='#fff9c4', 
                         edgecolor='#333333'))
    
    ax.annotate('Strongest\nbarrier effect', 
                xy=(3 + 2*width, 0.30), xytext=(3.5, 0.35),
                fontsize=9, ha='center',
                arrowprops=dict(arrowstyle='->', color='#333333', lw=1),
                bbox=dict(boxstyle='round,pad=0.3', facecolor='#fff9c4', 
                         edgecolor='#333333'))
    
    # Customize axes
    ax.set_ylabel('Effect Size (B)', fontsize=12, fontweight='bold')
    ax.set_xlabel('Implementation Barrier Type', fontsize=12, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(barriers, fontsize=11)
    ax.set_ylim(-0.15, 0.40)
    
    # Title
    ax.set_title('Barrier-Specific Effects on Endorsement Intentions\n(Decomposed into Direct and Indirect Pathways)',
                fontsize=13, fontweight='bold', pad=15)
    
    # Legend
    ax.legend(loc='lower left', fontsize=9, framealpha=0.95, ncol=2,
             bbox_to_anchor=(0, -0.22))
    
    # Grid
    ax.yaxis.grid(True, linestyle='--', alpha=0.3)
    ax.set_axisbelow(True)
    
    # Spine styling
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    # Add note
    ax.text(0.5, -0.35, 
            'Note. **p < .05. N = 189. Cost barriers show no significant effect. Availability and language barriers\n'
            'paradoxically show positive total effects on endorsement among educators who perceive benefits despite constraints.',
            transform=ax.transAxes, fontsize=9, style='italic', color='#666666',
            ha='center', va='top')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=dpi, bbox_inches='tight',
                    facecolor='white', edgecolor='none')
        print(f"Figure saved to {save_path}")
    else:
        plt.show()
    
    plt.close()


def create_barrier_summary_chart(save_path=None, dpi=300):
    """
    Create a simplified summary of barrier effects.
    """
    
    fig, ax = plt.subplots(figsize=(10, 5))
    
    barriers = ['Cost', 'Availability', 'Skill', 'Language']
    total_effects = [0.03, 0.22, 0.08, 0.30]
    colors = ['#9e9e9e', '#4caf50', '#9e9e9e', '#4caf50']
    
    bars = ax.barh(barriers, total_effects, color=colors, 
                   edgecolor='black', linewidth=1.5, height=0.6)
    
    # Add value labels
    for bar, val in zip(bars, total_effects):
        width = bar.get_width()
        label_x = width + 0.02 if width >= 0 else width - 0.02
        ha = 'left' if width >= 0 else 'right'
        ax.text(label_x, bar.get_y() + bar.get_height()/2,
                f'B = {val:.2f}', va='center', ha=ha, fontsize=11, fontweight='bold')
    
    # Significance markers
    ax.text(0.25, 1, '**', fontsize=14, fontweight='bold', color='#d32f2f', va='center')
    ax.text(0.33, 3, '**', fontsize=14, fontweight='bold', color='#d32f2f', va='center')
    
    ax.axvline(x=0, color='black', linewidth=1)
    ax.set_xlabel('Total Effect on Endorsement (B)', fontsize=12, fontweight='bold')
    ax.set_title('Barrier Effects Summary: The Paradox', fontsize=13, fontweight='bold')
    
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    # Add legend
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor='#4caf50', edgecolor='black', label='Significant positive effect'),
        Patch(facecolor='#9e9e9e', edgecolor='black', label='Non-significant')
    ]
    ax.legend(handles=legend_elements, loc='lower right', fontsize=10)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=dpi, bbox_inches='tight',
                    facecolor='white', edgecolor='none')
    else:
        plt.show()
    
    plt.close()


if __name__ == "__main__":
    # Generate figures
    create_barrier_effects_comparison(save_path='../outputs/figure4_barrier_effects.png')
    create_barrier_summary_chart(save_path='../outputs/figure4b_barrier_summary.png')
    print("Barrier effects charts created successfully!")
