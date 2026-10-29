pragma solidity ^0.4.18;

contract TokenICO {
    event Approval(address, address, uint256);
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    uint256 public icoRatio = 1000;
    uint256 public icoBegintime = 1525728000;
    uint256 public icoEndtime = 1528406399;
    address public icoSender;
    address public icoHolder;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event FundTransfer(address backer, uint amount, bool isContribution);

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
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

        emit Transfer(_from, _to, _value);
    }
    function withdraw() public{
        uint etherBalance = this.balance;
        icoHolder.transfer(etherBalance);
        emit FundTransfer(msg.sender, etherBalance, false);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        _transfer(msg.sender, _to, _value);
        return true;
    }
    function ico() payable public{
        require(now >= icoBegintime && now <= icoEndtime);
        uint256 tokens = icoRatio * 1 ether / 10 ** uint(10 - uint(decimals)) * msg.value;
        if(tokens == 0 || balanceOf[icoSender] < tokens){
            revert();
        }
        _transfer(icoSender, msg.sender, tokens);
        FundTransfer(msg.sender, msg.value, true);
    }
}

