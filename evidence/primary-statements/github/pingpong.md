# pingpong: his posts

10 posts by Weidmann, newest first. [All repositories](README.md)

## 2021-01-26 04:43: comment

on #8 Second account always unable to join room ([on GitHub](https://github.com/p-e-w/pingpong/issues/8#issuecomment-767292472))

> I've applied the fix suggested by @tulir, and it works for me now. Please test again. In particular, I am interested whether there are any more issues on FreeBSD specifically, as that is an often-neglected platform but I would still like it to work ideally.

## 2021-01-26 03:37: comment

on #8 Second account always unable to join room ([on GitHub](https://github.com/p-e-w/pingpong/issues/8#issuecomment-767274718))

> @tulir Thanks for the insight. It *does* work with Dendrite, which is why I didn't notice this bug until now. I guess I never tested using a Dendrite account as the one that creates the room, and a Synapse account as the one that joins.
> 
> > the server name at the end of room IDs is never used
> 
> That's highly unintuitive, and not at all clear from the spec. The spec makes it sound like `server_name` is an optional parameter for fine-control. Why wouldn't the homeserver use the name from the room ID if it is already there?

## 2021-01-23 04:25: comment

on #8 Second account always unable to join room ([on GitHub](https://github.com/p-e-w/pingpong/issues/8#issuecomment-765864287))

> Thank you for the high-quality report! It's so nice (and rare) to get this much useful information without having to ask.
> 
> <br>
> 
> First, to clear up what is happening here:
> 
> > The first creates a room, then immediately leaves.
> 
> For architectural reasons (the TUI, which uses the alternate screen, has to be closed before messages can be printed), fatal errors are currently reported from a deferred routine that is the last thing that runs before the program exits. This means they are printed as the last line of the debug output, regardless of when the underlying error occurs.
> 
> So the real sequence of events here is that the first client creates a room, the second client tries to join and fails, which is a fatal error, PingPong cleans up everything (leaving rooms, logging out), and only *then* is the error reported.
> 
> I apologize for this confusing behavior. I will look into how I can improve it.
> 
> <br>
> 
> Now, for the actual problem. PingPong delegates all interactions with homeservers to [Mautrix](https://github.com/tulir/mautrix-go). The following possibilities come to mind to explain what is happening in your case:
> 
> 1. There is a federation issue between matrix.org and fairydust.space.
> 2. There is a bug in Mautrix.
> 3. PingPong doesn't use Mautrix correctly.
> 
> I have tested PingPong with various combinations of accounts, including accounts on the same homeserver, accounts on separate homeservers, and accounts on homeservers running different software (Synapse and Dendrite). I have never encountered any problems, so my working hypothesis is that option (3) is unlikely.
> 
> To further debug this issue, it would help if you could do the following:
> 
> * Use separate Element instances to connect to both accounts simultaneously, then try to start a direct chat, which is essentially what PingPong does. Try to exchange messages. If that works, option (1) can be excluded.
> * Do the same thing, but with [gomuks](https://github.com/tulir/gomuks) instead of Element. Gomuks uses Mautrix as well, so if that also works, option (2) can be excluded.

## 2021-01-14 05:22: pull request

#7 Improve installation and usage instructions ([on GitHub](https://github.com/p-e-w/pingpong/pull/7))

> (empty)

## 2021-01-14 04:37: pull request

#6 Add golangci-lint to build workflow ([on GitHub](https://github.com/p-e-w/pingpong/pull/6))

> (empty)

## 2021-01-12 06:20: pull request

#5 Add screenshot to README ([on GitHub](https://github.com/p-e-w/pingpong/pull/5))

> (empty)

## 2021-01-12 06:13: issue

#4 README screenshot ([on GitHub](https://github.com/p-e-w/pingpong/issues/4))

> ![screenshot](https://user-images.githubusercontent.com/2702526/104276628-481ebb80-54cb-11eb-8b13-dc53378a6c08.png)

## 2021-01-11 06:03: pull request

#3 Add badges to README ([on GitHub](https://github.com/p-e-w/pingpong/pull/3))

> (empty)

## 2021-01-11 05:20: pull request

#2 Rename build workflow ([on GitHub](https://github.com/p-e-w/pingpong/pull/2))

> (empty)

## 2021-01-11 04:52: pull request

#1 Add build workflow ([on GitHub](https://github.com/p-e-w/pingpong/pull/1))

> (empty)
