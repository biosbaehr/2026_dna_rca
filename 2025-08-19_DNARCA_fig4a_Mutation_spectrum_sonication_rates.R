# This makes an acceptable graph detailing mutation rates with confidence intervals

rm(list = ls())
library(readxl)
library(ggplot2)
library(RColorBrewer)
library(scales)
library(ggtext)

brewer.pal(7, "PiYG")
#Remove the comment below this line to see the color schemes. Choose left and right for pink and green, respectively.
#"#E9A3C9" "#F7F7F7" "#4D9221"
#   PINK               GREEN
#"#C51B7D" "#E9A3C9" "#FDE0EF" "#F7F7F7" "#E6F5D0" "#A1D76A" "#4D9221""C:\Users\baehr\OneDrive\Desktop\LynchLab\Somatic Mutation\2025-08-16_DNARCA_FIG4a_new_mutation_spectra_sonication_RATES.xlsx""C:\Users\baehr\OneDrive\Desktop\LynchLab\Somatic Mutation\2025-07-25_DNARCA_FIG4a_new_mutation_spectra_sonication_RATES.xlsx"


mutspec <- read_excel("C:/Users/baehr/OneDRive/Desktop/LynchLab/Somatic Mutation/2025-08-16_DNARCA_FIG4a_new_mutation_spectra_sonication_RATES.xlsx")
mutspec$type <- factor(mutspec$type, levels = c("A:T > G:C", "G:C > A:T", "G:C > C:G", "G:C > T:A", "A:T > C:G", "A:T > T:A"))

#this creates point plots. i am looking for a bar plot.
#lookinpretty <- ggplot(mutspec, aes(mutation, rates)) + geom_point() + geom_errorbar(aes(ymin = low, ymax = high), width = .2, position = position_dodge(.9)) +xlab("Mutation Type") +ylab("??, base-sub/site/generation")
#print(lookinpretty)  + scale_y_continuous(limits = c(1*10^-10, 5*10^-7), trans='log10') + labs(title = "DNB-seq Mu-seq Mutation Spectrum") + theme(plot.title = element_text(hjust = 0.5)) + annotation_logticks(sides = "l")
#library(ggplot2)

#series %>%
#  ggplot(aes(time, value, group=factor(type, levels=1987:1984)))+
#  geom_col(aes(fill= factor(type)))+
#  guides(fill=guide_legend(title="type"))

lookinpretty <- ggplot(mutspec, aes(type, xform, group = factor(Experiment, levels = c("2025 MMR- MA Liquid",
                                                                                       "2025 MMR- DNB-seq Enz RCA",
                                                                                       "2025 MMR- Illumina Enz RCA",
                                                                                       "2025 S- Illumina Enz RCA",
                                                                                       "2025 MMR- Sonication RCA",
                                                                                       "2025 S- Sonication RCA")))) + 
  geom_col(aes(fill = factor(Experiment)), position="dodge") +
  geom_errorbar(aes(ymin = low, ymax = high), width = .2, position = position_dodge(.9)) +
  xlab("Mutation Type") +
  ylab("BPS/Base") +
  #geom_text(aes(label = rate), vjust = -0.5) +
  scale_fill_manual(values = c("#b524a4", "#4D9221","#E6AB02", "#7570B3", "#D95F02", "#1B9E77"), limits= c("2025 MMR- MA Liquid",
                                                                                                           "2025 MMR- DNB-seq Enz RCA",
                                                                                                           "2025 MMR- Illumina Enz RCA",
                                                                                                           "2025 S- Illumina Enz RCA",
                                                                                                           "2025 MMR- Sonication RCA",
                                                                                                           "2025 S- Sonication RCA")) +
  labs(fill = "Condition") + 
  scale_y_continuous(limits = c(0, 3.5*10^-5)) +
  labs(title = "Ultrasonication Induces DNA Damage") +
  theme(plot.title = element_text(hjust = 0.5, size = 18))+
  theme(legend.position = "none") +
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


print(lookinpretty) + 
  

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


z <- ((1.393772833 - 2.3542022) / (0.234540746) / sqrt(50))
p_value <- 2 * (1 - pnorm(abs(z)))

prop.test(x = 537, n = 1144, p = 0.05)
prop.test(x = 124, n = 1230, p = 0.05)
.0069 is inverse sd. 0.1009 + .0069, .0119 -.0069
9.28
10.63

# Function: Welch's t-test from summary statistics
welch_t_test <- function(mean1, sd1, n1, mean2, sd2, n2) {
  # t statistic
  t <- (mean1 - mean2) / sqrt((sd1^2/n1) + (sd2^2/n2))
  
  # degrees of freedom (Welch–Satterthwaite)
  df <- ((sd1^2/n1 + sd2^2/n2)^2) /
    (((sd1^2/n1)^2)/(n1-1) + ((sd2^2/n2)^2)/(n2-1))
  
  # two-sided p-value
  p <- 2 * (1 - pt(abs(t), df))
  
  return(c(t_stat = t, df = df, p_value = p))
}

# Your data
means <- c(1.8892126, 2.9487524, 2.3542022, 3.43675898)
means_obs <- c(2.13, 2.5096775, 1.393772833, 1.079365667)

sds <- c(0.214189823, 0.306496703, 0.234540746, 2.406047838)
sds_obs <- c(0.15, 0.496623978, 0.429496363, 0.384899588)

ns <- c(50, 50, 50, 50)
ns_obs <- c(15, 3, 3, 3)

# Apply function to all pairs
results <- mapply(welch_t_test, 
                  mean1 = means, sd1 = sds, n1 = ns, 
                  mean2 = means_obs, sd2 = sds_obs, n2 = ns_obs)

results <- t(results)  # transpose for readability
results <- as.data.frame(results)
results





# Welch's t-test from summary statistics
welch_t_test <- function(mean1, sd1, n1, mean2, sd2, n2) {
  # t statistic
  t <- (mean1 - mean2) / sqrt((sd1^2/n1) + (sd2^2/n2))
  
  # degrees of freedom (Welch–Satterthwaite)
  df <- ((sd1^2/n1 + sd2^2/n2)^2) /
    (((sd1^2/n1)^2)/(n1-1) + ((sd2^2/n2)^2)/(n2-1))
  
  # two-sided p-value
  p <- 2 * (1 - pt(abs(t), df))
  
  return(c(t_stat = t, df = df, p_value = p))
}

# Data from your updated table
means     <- c(7.9727052, 7.7889986, 7.5883526, 7.814728605)
means_obs <- c(9.91, 9.862376667, 5.257563333, 3.694446667)

sds     <- c(1.158983935, 1.28526517, 0.969349811, 4.278762361)
sds_obs <- c(0.675, 7.744284922, 1.513956251, 2.000578574)

ns     <- c(50, 50, 50, 50)
ns_obs <- c(15, 3, 3, 3)

# Run tests for each sim vs obs pair
results <- mapply(welch_t_test, 
                  mean1 = means, sd1 = sds, n1 = ns, 
                  mean2 = means_obs, sd2 = sds_obs, n2 = ns_obs)

# Format nicely
results <- as.data.frame(t(results))
results
