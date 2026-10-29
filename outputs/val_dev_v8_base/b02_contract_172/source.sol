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

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract DekzTokenSale {
    event OwnershipTransferred(address, address);
    using SafeMath for uint256;
    ERC20 public token;
    uint256 public startTime;
    uint256 public endTime;
    address public wallet;
    uint256 public rate;
    uint256 public weiRaised;
    address public owner;
    string[] public leaveMessage;
    event TokenPurchase(
        address indexed purchaser,
        address indexed beneficiary,
        uint256 value,
        uint256 amount
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function getMessageCount() public constant returns (uint256){
        return leaveMessage.length;
    }
    function changeDekzAddress(address newWallet) public onlyOwner returns(bool success){
        wallet = newWallet;
        return true;
    }
    function takeAllTheMoney(address _to) public onlyOwner returns(bool success){
        require(hasEnded());
        _to.transfer(this.balance);

        uint256 finalTokens = weiRaised.mul(1000000000000000000);
        token.transfer(_to, finalTokens);
        emit TokenPurchase(msg.sender, _to, 0, finalTokens);
        return true;
    }
    function getMessage(uint256 index) public view returns (string){
        require(index<=leaveMessage.length-1);
        return leaveMessage[index];
    }
    function buyTokens(address beneficiary) public payable {
        require(beneficiary != address(0));
        require(validPurchase());

        uint256 weiAmount = msg.value;

        uint256 tokens = weiAmount.mul(rate);

        weiRaised = weiRaised.add(weiAmount);

        token.transfer(beneficiary, tokens);
        emit TokenPurchase(
            msg.sender,
            beneficiary,
            weiAmount,
            tokens
        );

        forwardFunds();
    }
    function validPurchase() internal view returns (bool) {
        bool withinPeriod = now >= startTime && now <= endTime;
        bool nonZeroPurchase = msg.value != 0;
        return withinPeriod && nonZeroPurchase;
    }
    function forwardFunds() internal {
        wallet.transfer(msg.value);
    }
    function hasEnded() public view returns (bool) {
        return now > endTime;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function () external payable {
        buyTokens(msg.sender);
    }
}

