puts "\t\tOffer Rules Queue\tIngest POSTS"
5.downto(0) do |d|
  puts "#{d.days.ago.utc.strftime('%m-%d')}\t\t" + OfferRulesQueue.where(state: "queued", :created_at.gt => d.days.ago.utc.beginning_of_day).and(:created_at.lt => d.days.ago.utc.end_of_day).count.to_s +
       "\t\t\t" + ApplicationLog.all.where(operation: 'POST').and(:created_at.gt => d.days.ago.utc.beginning_of_day).and(:created_at.lt => d.days.ago.utc.end_of_day).count.to_s
end
