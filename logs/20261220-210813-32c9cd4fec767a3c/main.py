def process_scores(data): 
  if not data:
    return(0.0,[])
  total_score=sum(score for name,score in data)
  avg_score=round(total_score/len(data),2)
  sorted_data=sorted([name for name,score in data if score >= avg_score])
  return(avg_score,sorted_data)

data = eval(input())
print(str(process_scores(data)).replace("'",'"'))