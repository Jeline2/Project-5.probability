import scipy.stats as stats
#expected value = 10,probability of observing 12
prob1=starts.poisson.pmf(12,10)
print("Probability of rainning for exactly 612days:" ,prob1)
#expected value=10,probability of observing 12-18
prob2=stats.poisson.pmf(12,10)+stats.poisson.pmf(13,10)+stats.poisson.pmf(14,10)
print("Probability of raining for 12 days:",prob2)