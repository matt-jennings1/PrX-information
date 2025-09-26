This code samples PrX, based on the sinusoidal Pr7, and then estimates the MI content of each PrX. This is accelerated by a surrogate model which has been shown to be sufficiently accurate-- however, especially for extreme or 'unseen' cases, this may not be accurate due to the nature of neural networks. If enough computational power is at hand, it is recommended to skip surrogating unless necessary.



The process is more streamlined than hERG-information, requiring fewer scripts to be run, but there may be some errors if the data structure does not match what is expected. 



Note: ensure the solver compiles with the provided Makefile, and that a population of n virtual cells is present in ./params. The code to sample these can be found at https://github.com/matt-jennings1/hERG-information/ (gen\_params.py)



PRX\_sample.py : produces PrX signals and saves them to ./PRX\_samples



PrX\_DR\_sim.py : simulates specified number of samples for each PrX, and saves them in reduced dimensions to ./DR\_results



train\_surrogates.py : (optional) trains surrogate models using optimal architecture, and predicts the remaining samples for each PrX. The full results are then saved in ./DR\_aNN\_results. Ensure the training data size matches the number of samples simulated with PrX\_DR\_sim.py!



PrX\_MI\_estimate.py : estimates MI for each PrX. By default will look for AI-accelerated results in ./DR\_aNN\_results. 











