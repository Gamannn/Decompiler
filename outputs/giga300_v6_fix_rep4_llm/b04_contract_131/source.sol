pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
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

contract LeveragedContract {
    function deposit() internal { }
    event OwnershipTransferred(address, address);
    event TokensInEvent(address, uint256);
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
    event TokenOut(address indexed user,uint256 ethAmount,uint256 tokenAmount);

    function TokensIn(uint256 _amount) public{
        require(inRate != 0);
        uint256 maxAmount = address(this).balance.div(inRate);
        if(_amount > maxAmount){
            _amount = maxAmount;
        }
        require(_amount >= minLot);

        require(token.transferFrom(msg.sender, this, _amount));

        msg.sender.transfer(_amount.mul(inRate));
        uint256 fee = _amount.mul(leveRage);
        if((inRate.sub(fee)) < minRate){
            inRate = inRate.sub(fee);
            outRate = outRate.sub(_amount.mul(leveRage));
        }else{
            inRate = inRate.sub(fee);
            outRate = outRate.sub(_amount.mul(leveRage));
        }
        emit TokensInEvent(msg.sender,_amount);
    }
    function WithdrawEther(uint256 amount) external onlyOwner{
        require(this.balance >= amount);
        owner.transfer(amount);
    }
    function SetInRate(uint256 _inRate) public onlyOwner{
        inRate = _inRate;
    }
    function SetLot(uint256 _minLot) public onlyOwner{
        require(_minLot > 0);
        minLot = _minLot;
    }
    function WithdrawToken(address _tokenAddress, uint256 _amount) external onlyOwner{
        ERC20 _token = ERC20(_tokenAddress);
        require(_token.transfer(owner,_amount));
    }
    function ChangeToken(address newtoken) public onlyOwner{
        require(newtoken != 0x0);
        token = ERC20(newtoken);
    }
    function SetOutRate(uint256 newOutRate) public onlyOwner{
        outRate = newOutRate;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function () external payable{
        deposit();
    }
    function TokensOut() payable public{
        require(outRate != 0);
        uint256 amount = msg.value.div(outRate);
        require(amount >= minLot);
        uint256 balance = token.balanceOf(this);
        require(balance > 0);
        uint256 payBack = msg.value.mul(outRate);
        uint256 change = 0;
        if(payBack < msg.value){
            change = msg.value.sub(payBack);
        }
        if(change > 0){
            msg.sender.transfer(change);
        }
        token.transfer(msg.sender,amount);
        outRate = outRate.add(amount.mul(leveRage));
        inRate = inRate.add(amount.mul(leveRage));
        emit TokenOut(msg.sender,msg.value,amount);
    }
}

