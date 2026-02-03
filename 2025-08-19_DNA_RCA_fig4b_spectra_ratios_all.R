# This makes an acceptable graph detailing mutation rates with confidence intervals

rm(list = ls())
library(readxl)
library(ggplot2)
library(RColorBrewer)
library(scales)
library(ggtext)

#"C:\Users\baehr\Downloads\genes.gbk"

brewer.pal(7, "PiYG")
#Remove the comment below this line to see the color schemes. Choose left and right for pink and green, respectively.
#"#E9A3C9" "#F7F7F7" "#4D9221"
#   PINK               GREEN
#"#C51B7D" "#E9A3C9" "#FDE0EF" "#F7F7F7" "#E6F5D0" "#A1D76A" "#4D9221"
#


#"C:\Users\baehr\OneDrive\Desktop\LynchLab\Somatic Mutation\2025-07-25_DNA_RCA_fig4b_spectra_ratios_all.xlsx"

mutspec <- read_excel("C:/Users/baehr/OneDrive/Desktop/LynchLab/Somatic Mutation/2025-07-25_DNA_RCA_fig4b_spectra_ratios_all.xlsx")
mutspec$mut <- factor(mutspec$mut, levels = c("A:T>G:C", "G:C>A:T", "G:C>C:G", "G:C>T:A", "A:T>C:G", "A:T>T:A"))

#this creates point plots. i am looking for a bar plot.
#lookinpretty <- ggplot(mutspec, aes(mutation, rates)) + geom_point() + geom_errorbar(aes(ymin = low, ymax = high), width = .2, position = position_dodge(.9)) +xlab("Mutation Type") +ylab("??, base-sub/site/generation")
#print(lookinpretty)  + scale_y_continuous(limits = c(1*10^-10, 5*10^-7), trans='log10') + labs(title = "DNB-seq Mu-seq Mutation Spectrum") + theme(plot.title = element_text(hjust = 0.5)) + annotation_logticks(sides = "l")
#library(ggplot2)

#series %>%
#  ggplot(aes(time, value, group=factor(type, levels=1987:1984)))+
#  geom_col(aes(fill= factor(type)))+
#  guides(fill=guide_legend(title="type"))

lookinpretty <- ggplot(mutspec, aes(mut, freq, group = factor(strain, levels = c("2025 MMR- MA Liquid",
                                                                                       "2025 MMR- DNB-seq Enz RCA",
                                                                                       "2025 MMR- Illumina Enz RCA",
                                                                                       "2025 S- Illumina Enz RCA",
                                                                                       "2025 MMR- Sonication RCA",
                                                                                       "2025 S- Sonication RCA")))) + 
  geom_col(aes(fill = factor(strain)), position="dodge") +
  geom_errorbar(aes(ymin = low, ymax = high), width = .2, position = position_dodge(.9)) +
  xlab("Mutation Type") +
  ylab("Mutation Ratio") +
  #geom_text(aes(label = rate), vjust = -0.5) +
  scale_fill_manual(values = c("#b524a4", "#4D9221","#E6AB02", "#7570B3", "#D95F02", "#1B9E77"), limits= c("2025 MMR- MA Liquid",
                                                                                                           "2025 MMR- DNB-seq Enz RCA",
                                                                                                           "2025 MMR- Illumina Enz RCA",
                                                                                                           "2025 S- Illumina Enz RCA",
                                                                                                           "2025 MMR- Sonication RCA",
                                                                                                           "2025 S- Sonication RCA")) +
  labs(fill = "Condition") + 
  scale_y_continuous(limits = c(0, 0.88)) +
  labs(title = "An Excess of GC Mutations by Ratio Relative to MA") +
  theme(plot.title = element_text(hjust = 0.5, size = 18))+
  theme(legend.position = c(0.74, 0.76)) +
  theme(plot.title = ggtext::element_markdown()) + #allows italics in title
  theme(legend.text = element_text(size = 16),
        legend.title = element_text(size = 16),
        axis.text.x=element_text(size=12),
        axis.text.y = element_text(size=12),
        axis.title.y = element_text(size=14),
        axis.title.x = element_text(size=14))


#lookinpretty <- ggplot(mutspec, aes(type, rate, fill = growth)) + 
#  geom_col(color = "black", position="dodge") +
#  xlab("Mutation Type") +
#  ylab("base-sub/site/gen") +
#  #geom_text(aes(label = rate), vjust = -0.5) +
#  scale_fill_manual(values = c("#D95F02", "#1B9E77")) +
#  labs(fill = "Condition")


print(lookinpretty)
  

#######################
#######################
#########################

### LETS SEE ABOUT confidence intervals
# the below is a poisson approximation to provide 95% confidence intervals of counts, for example counts loaded onto a mutation spectrum. This is the method Hongan Long reports using. 

#load Low and High counts to excel file, re-calculate new rates.

#load Low and High counts to excel file, re-calculate new rates.

#mmr- "m-" enzfrag
library(epitools)
pois.approx(21)
pois.approx(19)
pois.approx(2)
pois.approx(5)
pois.approx(1)
pois.approx(2)

#s- hypermut enzfrag
pois.approx(16)
pois.approx(16)
pois.approx(4)
pois.approx(0)
pois.approx(0)
pois.approx(0)

#sm 3 sonicated frag
pois.approx(287)
pois.approx(1959)
pois.approx(67)
pois.approx(2231)
pois.approx(46)
pois.approx(2577)

#ss 3 sonicated frag s- hypermutator 3 repeats
pois.approx(301)
pois.approx(1184)
pois.approx(33)
pois.approx(914)
pois.approx(19)
pois.approx(1014)

#bgi 
pois.approx(146)
pois.approx(182)
pois.approx(20)
pois.approx(115)
pois.approx(22)
pois.approx(51)

prop.test()


