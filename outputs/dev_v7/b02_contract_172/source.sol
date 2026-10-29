pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract Decompiled {


    function getMessageCount() public view returns (uint256) {
        return messages.length;
    }
    function endTime() public view returns (uint256) {
        return endTime_;
    }
    function weiRaised() public view returns (uint256) {
        return weiRaised_;
    }
    function leaveMessage(string _message) public returns(bool){
        messageCount += 1;
        messages[messageCount] = _message;
        return true;
    }
    function changeDekzAddress(address _dekzAddress) public returns(bool){
        require(msg.sender==owner || msg.sender==dekzAddress);
        dekzAddress=_dekzAddress;
        return true;
    }
    function wallet() public view returns (address) {
        return _wallet;
    }
    function startTime() public view returns (uint256) {
        return startBlock;
    }
    function getMessage(uint _index) public view returns (string) {
        require(_index < messageCount);
        return messages[_index];
    }
    function owner() public view returns (address) {
        return _owner;
    }
    function buyTokens(address _beneficiary) public payable {
        require(_beneficiary != address(0));
        require(validPurchase());

        uint256 weiAmount = msg.value;

        uint256 tokens = weiAmount.mul(rate());
        weiRaised = weiRaised.add(weiAmount);

        token.mint(_beneficiary, tokens);
        emit TokenPurchase(msg.sender, _beneficiary, weiAmount, tokens);

        forwardFunds();
    }
    function validPurchase() internal view returns (bool) {
        bool withinPeriod = now >= startTime && now <= endTime;
        bool nonZeroPurchase = msg.value != 0;
        return withinPeriod && nonZeroPurchase;
    }
    function forwardFunds() internal {
    }
    function hasEnded() public view returns (bool) {
        return now > endTime();
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function token() public view returns(StandardToken) {
        return StandardToken(dekzContract);
    }
    function () payable public {
        buyTokens(msg.sender);
    }
    function rate() public view returns(uint256){
        return _rate;
    }
}


// dropped 2 malformed fragment(s) from the model output
