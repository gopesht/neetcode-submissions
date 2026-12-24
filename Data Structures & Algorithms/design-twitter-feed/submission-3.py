import time
class Twitter:

    def __init__(self):
        self.tweets = defaultdict(list)
        self.followers = defaultdict(set)
        self.time = 0
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((tweetId, self.time))
        self.time += 1
        
        

    def getNewsFeed(self, userId: int) -> List[int]:
        feed = self.tweets[userId][:]
        for f in self.followers[userId]:
           feed.extend(self.tweets[f])
        result = sorted(feed, key=lambda kv:kv[1], reverse=True)[:10]
        result = [r[0] for r in result]
        return result
        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followers[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followers[followerId].discard(followeeId)
        