import streamlit as st
if 'expenses_list' not in st.session_state:
  st.session_state.expenses_list=[]
def total_money(expenses):
  total=0
  for item in expenses:
    total+=item['Amount']
  return total
st.title('Expenses Tracker App')
item=st.text_input('Enter the item')
amount=st.number_input('Enter the amount',min_value=0)
category=st.selectbox('select category',['Food','Travel','Study','Other'])
if st.button('Add Expense'):
  st.session_state.expenses_list.append({'Item':item,'Amount':amount,'Category':category})
  st.success('Expense Added')
st.subheader('All Expenses')
st.table(st.session_state.expenses_list)
total=total_money(st.session_state.expenses_list)
st.write('Total Spent:',total)
