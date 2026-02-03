
# Clear workspace
rm(list = ls())

# Load required libraries
library(readxl)
library(ggplot2)
library(RColorBrewer)
library(scales)
library(ggtext)
library(dplyr)

# Load the data
#"C:\Users\baehr\Desktop\LynchLab\Somatic Mutation\2025-03-28_enzfrag_composite_fragsizes.xlsx"
van <- read_excel("C:/Users/baehr/Desktop/LynchLab/Somatic Mutation/2025-03-28_enzfrag_composite_fragsizes.xlsx")
# Plot
newhope <- ggplot(van, aes(x = fragsize, y = xavg)) + 
  geom_col(fill =  "#4D9221") +  # Use geom_col() instead of geom_bar()
  geom_errorbar(aes(ymin = xlow, ymax = xhigh), width = 0.2, position = position_dodge(0.9)) +
  xlab("Fragment Size (bp)") +
  ylab("Relative Abundance") + 
  
  # Set x-axis ticks every 10 bp
  scale_x_continuous(breaks = seq(min(van$fragsize), max(van$fragsize), by = 10)) + 
  
  scale_y_continuous(limits = c(0, 2*10^6), trans = 'log10') + 
  labs(title = "MNase Fragment Size Periodicity from ssDNA Circularization") +
  annotation_logticks(sides = "l") + # Log ticks on y-axis
  scale_y_log10(name = "Relative Abundance",
                breaks = c(1e-0, 1e1, 1e2, 1e3, 1e4, 1e5, 1e6),
                labels = scales::trans_format("log10", scales::math_format(10^.x))) +
  theme(plot.title = element_text(hjust = 0.5, size = 18),
        legend.text = element_text(size = 16),
        legend.title = element_text(size = 16),
        axis.text.x = element_text(size = 12),
        axis.text.y = element_text(size = 12),
        axis.title.y = element_text(size = 14),
        axis.title.x = element_text(size = 14),
        legend.position = "none")

# Print the plot
print(newhope)






#############################################################
newhope <- ggplot(van, aes(x = fragsize, y = xavg)) + 
  geom_col(fill =  "#4D9221") +  
  geom_errorbar(aes(ymin = xlow, ymax = xhigh), width = 0.2, position = position_dodge(0.9)) +
  xlab("Fragment Size (bp)") +
  ylab("Relative Abundance") + 
  
  scale_x_continuous(breaks = seq(min(van$fragsize), max(van$fragsize), by = 10)) + 
  
  scale_y_log10(limits = c(1, 2*10^6),  # Avoid zero
                breaks = c(1e0, 1e1, 1e2, 1e3, 1e4, 1e5, 1e6),
                labels = scales::trans_format("log10", scales::math_format(10^.x))) +
  
  labs(title = "MNase Fragment Size Periodicity from ssDNA Circularization") +
  annotation_logticks(sides = "l") +  
  theme(plot.title = element_text(hjust = 0.5, size = 18),
        legend.text = element_text(size = 16),
        legend.title = element_text(size = 16),
        axis.text.x = element_text(size = 12),
        axis.text.y = element_text(size = 12),
        axis.title.y = element_text(size = 14),
        axis.title.x = element_text(size = 14),
        legend.position = "none")

print(newhope)

