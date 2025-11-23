#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import matplotlib.pyplot as plt


# In[161]:


url = 'https://raw.githubusercontent.com/CSSEGISandData/COVID-19/refs/heads/master/csse_covid_19_data/csse_covid_19_time_series/time_series_covid19_confirmed_US.csv'
covid_df = pd.read_csv('time_series_covid19_confirmed_US.csv') #Use downloaded .csv file since link did not work


# In[162]:


covid_df.columns #inspect column names


# In[163]:


for item in covid_df.columns:
    print(item) #see all column names


# In[164]:


covid_df_UT = covid_df[covid_df['Province_State'] == 'Utah']
covid_df_FL = covid_df[covid_df['Province_State'] == 'Florida'] #Filter for necessary state data


# In[165]:


covid_df_UT = covid_df_UT.drop(columns=['UID', 'iso2', 'iso3', 'code3', 'FIPS', 'Country_Region', 'Lat', 'Long_', 'Combined_Key'])
covid_df_FL = covid_df_FL.drop(columns=['UID', 'iso2', 'iso3', 'code3', 'FIPS', 'Country_Region', 'Lat', 'Long_', 'Combined_Key']) #remove unused columns


# In[166]:


covid_df_UT = covid_df_UT.drop(columns=['Province_State'])
covid_df_UT
covid_df_FL = covid_df_FL.drop(columns=['Province_State'])
covid_df_FL #remove state column now since df label instead


# In[167]:


covid_df_transposed = covid_df_UT.T #transpose for easier plotting


# In[168]:


covid_df_transposed


# In[169]:


covid_df_transposed.columns = covid_df_transposed.iloc[0]
covid_df_transposed = covid_df_transposed.iloc[1:]
covid_df_transposed #fix column names


# In[171]:


"""plt.figure(figsize=(10, 6))
covid_df_transposed.plot(ax=plt.gca())
plt.title('Covid19 Cases by Date per County')
plt.xlabel('Date')
plt.ylabel('Case Counts')
plt.grid(True)
plt.legend(title='County')
plt.tight_layout()
plt.show()
"""
#code to preview UT data time series


# In[172]:


#Problem 1: Make a time series for all counties in Utah; Highlight a single column in a different color
import matplotlib.ticker as ticker 
grey_label_added = False
fig, ax = plt.subplots(figsize= (15, 6))
ax.plot(covid_df_transposed)
# Modify the colors of all lines (columns) and assign labels
for i, line in enumerate(ax.lines):
    if i == 7:
        line.set_color('red') 
        line.set_linewidth(2.5) # Make red line thicker for emphasis
        line.set_label('Davis County') # Label the selected county to highlight
    else:
        line.set_color('grey') 
        if not grey_label_added:
            line.set_label('Other Counties') # Label for all other grey lines
            grey_label_added = True

ax.legend(loc='upper left')# Add the legend to the plot
ax.xaxis.set_major_locator(ticker.MultipleLocator(75))#Change number of days between axes tick labels
ax.grid(True, color='grey', linestyle=':', linewidth=0.5) #Add gridlines

plt.title('Covid19 Cases by Date per County')
plt.legend(title='Counties')
plt.xlabel('Date')
plt.ylabel('Case Counts')
plt.show()


# In[173]:


print(covid_df_FL['3/9/23'].idxmax())
print(covid_df_FL['3/9/23'].max())
print(covid_df_FL.loc[384]) #identify max county in FL to date


# In[174]:


print(covid_df_UT['3/9/23'].idxmax())
print(covid_df_UT['3/9/23'].max())
print(covid_df_UT.loc[2976]) #identify max county in UT to date


# In[177]:


df1 = pd.DataFrame(covid_df_FL.loc[384])
df2 = pd.DataFrame(covid_df_UT.loc[2976])
joined_df = df1.join(df2, how='inner') #prepare a dataframe to make the Problem 2 plot


# In[178]:


joined_df.columns = joined_df.iloc[0]
joined_df = joined_df.iloc[1:]
joined_df #fix column names


# In[179]:


#Problem 2: Plot the max counties in UT and FL to date by running total with different colors
plt.figure(figsize=(10, 6))
joined_df.plot(ax=plt.gca())
plt.title('Covid19 Cases by Date per County')
plt.xlabel('Date')
plt.ylabel('Running Total Case Counts')
plt.grid(True)
plt.legend(title='County')
plt.tight_layout()
plt.show()


# In[180]:


SLC = joined_df['Salt Lake']
SLC= pd.DataFrame(SLC)
SLC #Prepare dataframe for problem 3


# In[181]:


previous_row = None
j=[]
for index, current_row in SLC.iterrows():
    if previous_row is not None:
        #Calculate the difference between running total counts in current and previous rows
        difference = current_row['Salt Lake'] - previous_row['Salt Lake']
        print(f"New Cases: {difference}")
        j.append(difference)
    else:
        print(f"Current row (index {index}): {current_row['Salt Lake']} (No previous row)")

    # Update previous_row for the next iteration
    previous_row = current_row.copy() # Use .copy() to avoid modifying the original DataFrame if current_row is modified


# In[182]:


print(j) #see successful creation of a list with values by date


# In[183]:


SLC= SLC.iloc[1:]
SLC #removed first date since no valid new case count for that date


# In[184]:


new_cases = pd.DataFrame(j)
new_cases.columns = ['New Cases']
new_cases #create df from list and title column


# In[185]:


new_cases.index = SLC.index
joined_new_cases = SLC.join(new_cases, how = 'inner')
joined_new_cases #merge columns giving two y-axes


# In[186]:


#Problem 3: Create a single plot with two y-axes that share x-axis; 2 y-axes are running total in SL county and New cases in SL county by Date
fig, ax1 = plt.subplots(figsize = (15,6))
x = joined_new_cases.index
y1 = joined_new_cases['Salt Lake']
y2 = joined_new_cases['New Cases']
# Plot the first line on the first y-axis (left)
ax1.plot(x, y1, 'b-', label='Running Case Count Total by Date')
ax1.set_xlabel('Date')
ax1.set_ylabel('Running Case Count Total', color='b')
ax1.tick_params(axis='y', labelcolor='b')

# Create a second set of axes that shares the x-axis
ax2 = ax1.twinx()

# Plot the second line on the second y-axis (right)
ax2.plot(x, y2, 'r-', label='New Cases by Date')
ax2.set_ylabel('New Cases', color='r')
ax2.tick_params(axis='y', labelcolor='r')

# Add a legend for both lines
# Combine the handles and labels from both axes
lines = ax1.get_lines() + ax2.get_lines()
labels = [l.get_label() for l in lines]
ax1.legend(lines, labels, loc='upper left')
ax1.xaxis.set_major_locator(ticker.MultipleLocator(75))
plt.title('Salt Lake County Running Case Counts and New Cases by Date')
plt.show()


# In[187]:


stacked = covid_df_transposed[1142:]
stacked #prepare to date running total case counts by county


# In[188]:


#Problem 4: Create a stacked bar chart to show proportion of total cases in each county of Utah to date (filtered out zero count counties)
import matplotlib.cm as cm
num_components = 14
cmap = cm.get_cmap('gist_rainbow') #use this color palette for better differentiation between counties
colors = [cmap(i/num_components) for i in range(num_components)]
columns_to_keep = (stacked != 0).all(axis=0) #filter to keep only the counties with non-zero running total cases
# Filter the DataFrame to keep only those columns
stacked= stacked.loc[:, columns_to_keep]
ax = stacked.plot(kind='bar', stacked=True, rot=0, figsize = (6, 20), color = colors) # rot=0 prevents x-axis label rotation
ax.set_ylabel("Running Total Cases")
ax.set_xlabel("Date")
ax.set_title("Running Total Cases by County")
plt.legend(title="Counties")
plt.show()


# In[ ]:




