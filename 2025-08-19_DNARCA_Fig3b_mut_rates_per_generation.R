rm(list = ls())

# Load required libraries
library(readxl)
library(ggplot2)
library(RColorBrewer)
library(scales)
library(ggtext)
library(dplyr)

# Read in the data
targs4 <- read_excel("C:/Users/baehr/OneDrive/Desktop/LynchLab/Somatic Mutation/2025-08-02_DNA_RCA_rates_pergeneration_fig3b.xlsx")

# Factor to force order on x-axis
targs4$experiment <- factor(targs4$experiment, levels = c(
  "2012 WT E.c MA",
  "2014 WT Yeast MA",
  "2013 Lou RCA (Yeast) No Repair",
  "2013 Lou RCA (Yeast) w/ Repair",
  "2025 MMR- E.c MA Liquid",
  "2025 MMR- DNB-seq Enz RCA",
  "2025 MMR- Illumina Enz RCA",
  "2025 MMR- Sonication RCA",
  "2022 S- 406-1 E.c MA",
  "2025 S- Illumina Enz RCA",
  "2025 S- Sonication RCA"
))

# Add shape mapping
targs4$shape <- ifelse(targs4$experiment %in% c(
  "2012 WT E.c MA",
  "2014 WT Yeast MA",
  "2025 MMR- E.c MA Liquid",
  "2022 S- 406-1 E.c MA"
), 15, 16)  # 15 = square, 16 = circle

# Define the color palette
colors <- c("#950052","#666666", "#0099cc","#0f4d6a","#b524a4", "#4D9221", "#E6AB02","#D95F02", "#e398af", "#7570B3","#1B9E77")

# Plot
newhope <- ggplot(targs4, aes(x = experiment, y = mutationrate)) + 
  geom_point(aes(color = experiment, shape = factor(shape)), size = 4) +
  scale_color_manual(values = colors) +
  scale_shape_manual(values = c("15" = 15, "16" = 16)) +
  geom_errorbar(aes(ymin = low, ymax = high), width = 0.2, position = position_dodge(0.9)) +
  geom_vline(xintercept = c(4.5, 8.5), linetype = "solid", color = "gray30", linewidth = 1) +
  xlab("Experiment") +
  ylab("Mutation Rate") + 
  theme(axis.text.x = element_text(angle = 50, hjust = 1)) + 
  scale_y_continuous(limits = c(2 * 10^-10, 3 * 10^-4), trans = 'log10') + 
  labs(title = "DNA RCA Mutation Rates Do Not Recapitulate MA", color = "Experiment") +
  annotation_logticks(sides = "l") +
  scale_y_log10(name = "BPS/'site'/gen",
                breaks = c(1e-4, 1e-5, 1e-6, 1e-7, 1e-8, 1e-9),
                labels = trans_format("log10", math_format(10^.x))) +
  theme(plot.title = element_text(hjust = 0.5, size = 16),
        legend.text = element_text(size = 16),
        legend.title = element_text(size = 16),
        axis.text.x = element_text(size = 12),
        axis.text.y = element_text(size = 12),
        axis.title.y = element_text(size = 14),
        axis.title.x = element_text(size = 14),
        legend.position = "none")

# Print the plot
print(newhope)

