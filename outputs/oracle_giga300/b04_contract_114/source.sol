pragma solidity ^0.5.11;

contract BonusToken {
    address payable owner;
    address payable newOwner;
    uint256 public totalSupply;
    string public symbol;
    string public name;
    uint8 public decimals;
    mapping (address=>uint256) balances;
    mapping (address=>mapping (address=>uint256)) allowed;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _amount) public returns (bool success) {
        allowed[msg.sender][_spender]=_amount;
        emit Approval(msg.sender, _spender, _amount);
        return true;
    }
    function transferFrom(address _from,address _to,uint256 _amount) public returns (bool success) {
        require (balances[_from]>=_amount&&allowed[_from][msg.sender]>=_amount&&_amount>0&&balances[_to]+_amount>balances[_to]);
        balances[_from]-=_amount;
        allowed[_from][msg.sender]-=_amount;
        balances[_to]+=_amount;
        emit Transfer(_from, _to, _amount);
        return true;
    }
    function rate() public view returns (uint eth){
        return block.number;
    }
    function balanceOf(address _owner) view public returns (uint256 balance) {return balances[_owner];}
    function acceptOwnership() public {
        if (msg.sender == newOwner) {
            owner = newOwner;
        }
    }
    function changeOwner(address payable _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
    function transfer(address _to, uint256 _amount) public returns (bool success) {
        require (balances[msg.sender]>=_amount&&_amount>0&&balances[_to]+_amount>balances[_to]);
        balances[msg.sender]-=_amount;
        balances[_to]+=_amount;
        emit Transfer(msg.sender,_to,_amount);
        return true;
    }
    function allowance(address _owner, address _spender) view public returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function sell(uint256 _amount) public returns (bool ok){
        require(_amount>0&&balances[msg.sender]>=_amount&&_amount*block.number<=address(this).balance);
        balances[msg.sender]-=_amount;
        totalSupply-=_amount;
        uint256 eth = _amount*block.number;
        uint256 fee = eth*1/100;
        msg.sender.transfer(eth-fee);
        owner.transfer(fee);
        return true;
    }
    function () payable external {
        if (msg.value>0) {
          uint256 tkn = msg.value/block.number;
          totalSupply+=tkn;
          balances[msg.sender]+=tkn;
        }
    }
}

