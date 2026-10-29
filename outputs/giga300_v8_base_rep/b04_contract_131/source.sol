pragma solidity ^0.4.24;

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

contract SwapDEX {
    using SafeMath for uint256;
    address public owner;
    ERC20 public token;
    uint256 public inRate;
    uint256 public outRate;
    uint256 public minRate;
    uint256 public minLot;
    uint256 public leveRage;
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
}

contract ERC20 is ERC20Basic {
    event Approval(address indexed owner, address indexed spender, uint256 value);

    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    function TokensIn(uint256 ethervalue) public{
    require(inRate != 0);
    uint256 maxTokens = address(this).balance.div(inRate);
    if(ethervalue > maxTokens) ethervalue = maxTokens;
    require(ethervalue >= minLot);
    uint256 tokens = ethervalue.mul(inRate);
    require(token.transferFrom(msg.sender,address(this),tokens));
    msg.sender.transfer(tokens);
    uint256 fee = tokens.mul(leveRage);
    inRate -= fee;
    outRate -= fee.mul(inRate);
    emit TokenIn(msg.sender,tokens);
    }
    function WithdrawEther(uint256 amount) public onlyOwner {
    require(address(this).balance >= amount);
    owner.transfer(amount);
    }
    function SetInRate(uint256 newInRate) public onlyOwner {
    inRate = newInRate;
    }
    function SetLot(uint256 newLot) external onlyOwner{
        require(newLot > 0);
        minLot = newLot;
    }
    function WithdrawToken(ERC20 tokenAddr,address to,uint256 amount) external onlyOwner{

        require(tokenAddr.transfer(to,amount));
    }
    function ChangeToken(address newToken) external onlyOwner{
        require(newToken != address(0));
        token = ERC20(newToken);
    }
    function SetOutRate(uint256 newOutRate) external onlyOwner{
        outRate = newOutRate;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function () external payable{
        TokensOut();
    }
    function TokensOut() public payable {
        require(outRate != 0);
        uint256 tokens = msg.value.div(outRate);
        require(tokens >= minLot);
        uint256 ethBalance = token.balanceOf(this);
        require(ethBalance > 0);

        uint256 fee = 0;
        if(msg.value > ethBalance.mul(outRate)){
            fee = msg.value - ethBalance.mul(outRate);
        }

        if(fee > 0){
            msg.sender.transfer(fee);
        }

        require(token.transfer(msg.sender, tokens));
        outRate += tokens*leveRage;
        inRate += tokens*inRate;
        emit TokenTransferred(msg.sender,msg.value,tokens);
    }
}

