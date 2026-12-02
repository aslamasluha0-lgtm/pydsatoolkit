class Solution(object):
    def isSubsequence(self, s, t):
        """
        Check whether string s is a subsequence of string t.

        A subsequence keeps the relative order of characters but does not
        need them to be contiguous. Example: "ace" is a subsequence of "abcde".

        :type s: str  -> the candidate subsequence
        :type t: str  -> the main string we search in
        :rtype: bool  -> True if s is a subsequence of t, else False
        """

        # Pointer for s: tracks how many characters of s we have matched so far
        ps = 0

        # Pointer for t: scans through t one character at a time
        pt = 0

        # Keep going while both strings still have characters to examine.
        # - If ps reaches len(s), every character of s has been matched (success).
        # - If pt reaches len(t), there is nothing left to match against (stop).
        while ps < len(s) and pt < len(t):

            # If the current characters match, we found s[ps] inside t,
            # so move ps forward to look for the next character of s.
            if s[ps] == t[pt]:
                ps = ps + 1

            # Always move pt forward, whether or not there was a match.
            # This pointer never moves backward, so each character of t
            # is looked at at most once.
            pt = pt + 1

        # If ps reached the end of s, all characters of s were found in t
        # in the correct order, so s is a subsequence of t.
        # (ps == len(s) is equivalent; ps never exceeds len(s).)
        return ps >= len(s)