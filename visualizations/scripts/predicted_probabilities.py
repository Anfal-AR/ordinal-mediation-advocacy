"""
Predicted Endorsement Probabilities (Figure 3)

Creates a stacked bar chart showing predicted endorsement probabilities
across different perception profiles from the ordinal logistic regression model.

Author: Anfal Rababah
Paper: Analyzing the Gap Between AI Adoption and Advocacy
"""

import matplotlib.pyplot as plt
import numpy as np

def create_predicted_probabilities(save_path=None, dpi=300):
    """
    Create publication-quality predicted probabilities chart.
    
    Parameters:
    -----------
    save_path : str, optional
        Path to save the figure. If None, displays interactively.
    dpi : int
        Resolution for saved figure (default: 300)
    """
    
    # Data from paper - Predicted probabilities by perception profile
    profiles = [
        'Most Favorable\n(+Student, +Work, +Efficiency)',
        'Mixed Positive\n(+Student, Neutral Work,\n+Efficiency)',
        'Mixed Neutral\n(+Student, Neutral Work,\nNeutral Efficiency)',
        'Mixed Negative\n(No Student, Neutral Work,\nNeutral Efficiency)',
        'Most Unfavorable\n(No Student, −Work,\n−Efficiency)'
    ]
    
    # Probabilities for each category [Would Not, Uncertain, Would Recommend]
    prob_not_recommend = [0.14, 0.15, 0.25, 0.45, 0.64]
    prob_uncertain = [0.08, 0.20, 0.27, 0.28, 0.23]
    prob_recommend = [0.78, 0.65, 0.48, 0.27, 0.13]
    
    # Create figure
    fig, ax = plt.subplots(figsize=(12, 7))
    
    # Bar positions
    x = np.arange(len(profiles))
    width = 0.65
    
    # Create stacked bars
    bars1 = ax.bar(x, prob_not_recommend, width, label='Would Not Recommend',
                   color='#ef5350', edgecolor='white', linewidth=0.5)
    bars2 = ax.bar(x, prob_uncertain, width, bottom=prob_not_recommend,
                   label='Uncertain', color='#ffb74d', edgecolor='white', linewidth=0.5)
    bars3 = ax.bar(x, prob_recommend, width, 
                   bottom=np.array(prob_not_recommend) + np.array(prob_uncertain),
                   label='Would Recommend', color='#66bb6a', edgecolor='white', linewidth=0.5)
    
    # Add percentage labels
    for i in range(len(profiles)):
        # Would Not Recommend
        if prob_not_recommend[i] >= 0.10:
            ax.text(x[i], prob_not_recommend[i]/2, f'{int(prob_not_recommend[i]*100)}%',
                   ha='center', va='center', fontsize=10, fontweight='bold', color='white')
        
        # Uncertain
        mid_uncertain = prob_not_recommend[i] + prob_uncertain[i]/2
        if prob_uncertain[i] >= 0.10:
            ax.text(x[i], mid_uncertain, f'{int(prob_uncertain[i]*100)}%',
                   ha='center', va='center', fontsize=10, fontweight='bold', color='black')
        
        # Would Recommend
        mid_recommend = prob_not_recommend[i] + prob_uncertain[i] + prob_recommend[i]/2
        ax.text(x[i], mid_recommend, f'{int(prob_recommend[i]*100)}%',
               ha='center', va='center', fontsize=11, fontweight='bold', color='white')
    
    # Add arrow showing 65 percentage point difference
    ax.annotate('', xy=(0, 0.92), xytext=(4, 0.92),
                arrowprops=dict(arrowstyle='<->', color='black', lw=2))
    ax.text(2, 0.96, '65 percentage point difference', ha='center', va='bottom',
            fontsize=10, fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='white', 
                     edgecolor='black', linewidth=1))
    
    # Customize axes
    ax.set_ylabel('Predicted Probability', fontsize=12, fontweight='bold')
    ax.set_xlabel('Perception Profile', fontsize=12, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(profiles, fontsize=9, ha='center')
    ax.set_ylim(0, 1.05)
    ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax.set_yticklabels(['0%', '20%', '40%', '60%', '80%', '100%'])
    
    # Title
    ax.set_title('Predicted Endorsement Probabilities Across Perception Profiles\n(from Ordinal Logistic Regression Model)',
                fontsize=13, fontweight='bold', pad=15)
    
    # Legend
    ax.legend(loc='upper right', fontsize=10, framealpha=0.95,
             title='Endorsement Category', title_fontsize=10)
    
    # Grid
    ax.yaxis.grid(True, linestyle='--', alpha=0.3)
    ax.set_axisbelow(True)
    
    # Spine styling
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    # Add note
    ax.text(0.5, -0.18, 
            'Note. Profiles based on combinations of perceived student effects, teacher work effects, and efficiency comparisons.\n'
            'AI user status held constant at "user." Model: McFadden R² = .578, Nagelkerke R² = .789.',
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


if __name__ == "__main__":
    # Generate figure
    create_predicted_probabilities(save_path='../outputs/figure3_predicted_probabilities.png')
    print("Predicted probabilities chart created successfully!")
