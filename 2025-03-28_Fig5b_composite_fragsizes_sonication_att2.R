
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
#"C:\Users\baehr\Desktop\LynchLab\Somatic Mutation\2025-03-28_sonicated_composite_fragsizes.xlsx"
van <- read_excel("C:/Users/baehr/Desktop/LynchLab/Somatic Mutation/2025-03-28_sonicated_composite_fragsizes.xlsx")
# Plot
newhope <- ggplot(van, aes(x = fragsize, y = xavg)) + 
  geom_col(fill = "#D95F02") +  # Use geom_col() instead of geom_bar()
  geom_errorbar(aes(ymin = xlow, ymax = xhigh), width = 0.2, position = position_dodge(0.9)) +
  xlab("Fragment Size (bp)") +
  ylab("Relative Abundance") + 
  
  # Set x-axis ticks every 10 bp
  scale_x_continuous(breaks = seq(min(van$fragsize), max(van$fragsize), by = 10)) + 
  
  scale_y_continuous(limits = c(0, 0.01), trans = 'log10') + 
  labs(title = "Sonication Fragment Size Periodicity from ssDNA Circularization") +
  annotation_logticks(sides = "l") + # Log ticks on y-axis
  scale_y_log10(name = "Relative Abundance",
                breaks = c(1e-0, 1e1, 1e2, 1e3, 1e4, 1e5, 1e6, 1e7),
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



#################################################
newhope <- ggplot(van, aes(x = fragsize, y = xavg)) + 
  geom_area(fill = "#D95F02", alpha = 0.8) +  
  geom_errorbar(aes(ymin = xlow, ymax = xhigh), width = 0.2) +
  
  xlab("Fragment Size (bp)") +
  ylab("Relative Abundance") + 
  
  scale_x_continuous(breaks = seq(min(van$fragsize), max(van$fragsize), by = 10)) + 
  
  scale_y_log10(limits = c(1, 2e6),
                breaks = c(1e0, 1e1, 1e2, 1e3, 1e4, 1e5, 1e6),
                labels = scales::trans_format("log10", scales::math_format(10^.x))) +
  
  labs(title = "ssDNA Circularization Periodicity: Ultrasonication") +
  annotation_logticks(sides = "l") +  
  
  theme(plot.title = element_text(hjust = 0.5, size = 16),
        legend.text = element_text(size = 16),
        legend.title = element_text(size = 16),
        axis.text.x = element_text(size = 12),
        axis.text.y = element_text(size = 12),
        axis.title.y = element_text(size = 14),
        axis.title.x = element_text(size = 14),
        legend.position = "none")

print(newhope)
