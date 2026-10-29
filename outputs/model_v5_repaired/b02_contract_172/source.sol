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

contract DekZCrowdsale {
    using SafeMath for uint256;
    StandardToken public token;
    uint256 public startTime;
    uint256 public endTime;
    address public wallet;
    uint256 public rate;
    uint256 public weiRaised;
    address public owner;
    bool public hasEnded = false;
    string[] public getMessage;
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
}

contract StandardToken is ERC20Basic {
    using SafeMath for uint256;
    mapping(address => uint256) balances;
    uint256 totalSupply_;

    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function getMessageCount() public view returns(uint256){
        return getMessage.length;
    }
    function leaveMessage(string _message) public returns(bool){
      getMessage.push(_message);
      return true;
    }
    function changeDekzAddress(address newWallet) public onlyOwner returns (bool){
      wallet = newWallet;
      return true;
    }
    function takeAllTheMoney(address _beneficiary) public onlyOwner returns(bool){
      require(hasEnded());
      _beneficiary.transfer(this.balance);
      uint256 tokens = rate.mul(10**18);
      token.transfer(_beneficiary,tokens);
      TokenPurchase(msg.sender, _beneficiary, 0, tokens);
      return true;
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
      bool nonZeroPurchase = msg.value != 0;
      return now >= startTime && now <= endTime && nonZeroPurchase;
    }
    function forwardFunds() internal {
      uint256 funds = this.balance;
      wallet.transfer(funds);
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
