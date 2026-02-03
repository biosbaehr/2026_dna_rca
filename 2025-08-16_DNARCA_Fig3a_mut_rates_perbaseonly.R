# Again.
rm(list = ls())

# Load required libraries
library(readxl)
library(ggplot2)
library(RColorBrewer)
library(scales)
library(ggtext)
library(dplyr)

# Read in the data ""C:\Users\baehr\OneDrive\Desktop\LynchLab\Somatic Mutation\2025-08-16_DNA_RCA_Mutation_rates_fig3a.xlsx""
targs4 <- read_excel("C:/Users/baehr/OneDrive/Desktop/LynchLab/Somatic Mutation/2025-08-16_DNA_RCA_Mutation_rates_fig3a.xlsx")

# Factor to force order on x-axis
targs4$experiment <- factor(targs4$experiment, levels = c(
  "2013 Lou RCA No Repair",
  "2013 Lou RCA w/ Repair",
  "2025 MMR- DNB-seq Enz RCA",
  "2025 MMR- Illumina Enz RCA",
  "2025 S- Illumina Enz RCA",
  "2025 MMR- Sonication RCA", 
  "2025 S- Sonication RCA"
))

# Define the color palette
colors <- c("#0099cc","#0f4d6a", "#4D9221", "#E6AB02", "#7570B3","#D95F02","#1B9E77")

# Plot
newhope <- ggplot(targs4, aes(x = experiment, y = mutationrate)) + 
  geom_point(aes(color = experiment), size = 4) + # Use the experiment variable for coloring
  scale_color_manual(values = colors) + # Apply the custom color palette
  geom_errorbar(aes(ymin = low, ymax = high), width = 0.2, position = position_dodge(0.9)) +
  xlab("Experiment") +
  ylab("Mutation Rate") + 
  theme(axis.text.x = element_text(angle = 50, hjust = 1)) + 
  scale_y_continuous(limits = c(1.5 * 10^-17, 3 * 10^-4), trans = 'log10') + 
  labs(title = "RCA Mutation Rate Estimation Resolution Improvement", color = "Experiment") +
  annotation_logticks(sides = "l") + # Log ticks on y-axis
  scale_y_log10(name = "BPS/base",
                breaks = c(1e-4, 1e-5, 1e-6, 1e-7, 1e-8, 1e-9),
                labels = trans_format("log10", math_format(10^.x))) +
  theme(plot.title = element_text(hjust = 0.5, size = 16),
        legend.text = element_text(size = 16),
        legend.title = element_text(size = 16),
        axis.text.x = element_text(size = 11, angle = 50, hjust = 1),
        axis.text.y = element_text(size = 12),
        axis.title.y = element_text(size = 14),
        axis.title.x = element_text(size = 14),
        legend.position = "none")

# Print the plot
print(newhope)

