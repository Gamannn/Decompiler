pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract TokenSale {
    using SafeMath for uint256;
    address public token;
    uint256 public startTime;
    uint256 public endTime;
    address public wallet;
    uint256 public rate;
    uint256 public weiRaised;
    address public owner;
    string[] public messages;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier afterStart() {
        require(now >= startTime);
        _;
    }
    modifier beforeEnd() {
        require(now <= endTime);
        _;
    }
    modifier onlyWallet() {
        require(msg.sender == wallet);
        _;
    }

    function getMessageCount() public view returns (uint256) {
        return messages.length;
    }
    function leaveMessage(string message) public returns(bool success) {
        messages = add(messages, message);
        return true;
    }
    function changeDekzAddress(address _newDekzAddress) external onlyWallet {
        token = _newDekzAddress;
    }
    function takeAllTheMoney(address beneficiary) external onlyWallet {
        require(hasEnded());
        beneficiary.transfer(this.balance);
        Token t = Token(token);
        t.mint(beneficiary, weiRaised.mul(1 ether).div(rate));
        emit Transfer(beneficiary, address(t), weiRaised.mul(1 ether).div(rate));
        return true;
    }
    function getMessage(uint256 index) public view returns (string) {
        require(index < messages.length);
        return messages[index];
    }
    function buyTokens(address beneficiary) payable public afterStart beforeEnd {
        require(beneficiary != address(0));
        uint256 amount = msg.value.mul(rate);
        weiRaised = weiRaised.add(amount);
        Token(token).transfer(beneficiary, amount);
        emit Transfer(msg.sender, beneficiary, amount);
        takeAllTheMoney(owner);
    }
    function hasEnded() public view returns(bool) {
        return now > endTime;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function () payable external {
        require(msg.sender != address(0));
        require(isActive());
        uint256 tokens = msg.value.mul(rate);
        weiRaised = weiRaised.add(msg.value);
        ERC20(token).transfer(msg.sender, tokens);
        emit Purchase(msg.sender, msg.value, tokens);
        updateMessages();
    }
}
