pragma solidity ^0.4.18;

contract TokenICO {
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    uint256 public icoRatio;
    uint256 public icoEndtime;
    address public icoSender;
    address public icoHolder;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_value <= allowance[_from][msg.sender]);
        allowance[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {

        require(_to != 0x0);

        require(balanceOf[_from] >= _value);

        require(balanceOf[_to] + _value > balanceOf[_to]);

        uint previousBalances = balanceOf[_from] + balanceOf[_to];

        balanceOf[_from] -= _value;

        balanceOf[_to] += _value;
        assert(balanceOf[_from] + balanceOf[_to] == previousBalances);

        Transfer(_from, _to, _value);
    }
    function withdraw() public{
        uint256 etherBalance = this.balance;
        icoHolder.transfer(etherBalance);
        Withdraw(icoHolder,msg.sender,etherBalance);
    }
    function Withdraw(address sender,address receiver,uint256 amount) internal{

        receiver.transfer(amount);
    }
    function transfer(address _to, uint256 _value) public {
        _transfer(msg.sender, _to, _value);
    }
    function () payable external{
        if(block.timestamp>icoEndtime){
            uint256 amount=icoRatio*msg.value*(10**uint256(decimals))/1 ether;
            require(amount!=0 && balanceOf[icoSender]>=amount);
            _transfer(icoSender,msg.sender,amount);
            Transfer(msg.sender,msg.sender,amount); // Change msg.value to msg.sender
        }else{
            revert();
        }
    }
}