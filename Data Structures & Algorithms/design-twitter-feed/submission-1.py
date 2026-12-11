class Twitter:

    def __init__(self):
        self.time = 0
        self.tweetMap = defaultdict(list)
        self.followMap = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweetMap[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        heap = []

        users = self.followMap[userId] | {userId}

        for uid in users:
            if self.tweetMap[uid]:
                index = len(self.tweetMap[uid]) - 1
                time, tweetId = self.tweetMap[uid][index]

                heap.append((-time, tweetId, uid, index))

        heapq.heapify(heap)

        while heap and len(res) < 10:
            time, tweetId, uid, index = heapq.heappop(heap)

            res.append(tweetId)

            index -= 1

            if index >= 0:
                time, tweetId = self.tweetMap[uid][index]

                heapq.heappush(
                    heap, (-time, tweetId, uid, index)
                )

        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].discard(followeeId)
