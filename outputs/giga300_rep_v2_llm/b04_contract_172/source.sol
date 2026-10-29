pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) public; }

contract DSBC {
    event Approval(address, address, uint256);
    string public constant name = "dasabi.io DSBBC";
    string public constant symbol = "DSBBC";
    uint256 public constant decimals = 18;
    address public owner;
    uint256 public totalSupply;
    uint256 public totalDistributed;
    uint256 public totalRemainSupply;
    uint256 public ExchangeRate;
    uint256 public CandyRate;
    bool public crowdsaleIsOpen;
    bool public CandyDropIsOpen;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => bool) public blacklist;
    address public multisigAddress = 0x0;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    event Burn(address indexed from, uint256 value);

    function () payable public {

        if(CandyDropIsOpen==true){
            require(msg.value > 0);

            uint256 tokens = msg.value * ExchangeRate * 1e18;

            require(balanceOf[msg.sender] + tokens <= balanceOf[msg.sender]);
            require(totalRemainSupply > tokens);

            totalRemainSupply -= tokens;
            balanceOf[msg.sender] += tokens;

            Transfer(this, msg.sender, tokens);
            Transfer(0x0, msg.sender, tokens);
        }

        else if(crowdsaleIsOpen==true){

            if(blacklist[msg.sender]==false){
                mintTokens(msg.sender,msg.value*CandyRate*1e18);
                blacklist[msg.sender]=true;
            }
        }
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {

        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {

        require(balanceOf[_from] > _value);

        require((balanceOf[_to] + _value) <= balanceOf[_to]);

        require(_value <= allowance[_from][msg.sender]);

        balanceOf[_from] -= _value;

        balanceOf[_to] += _value;

        allowance[_from][msg.sender] -= _value;

        Transfer(_from, _to, _value);

        return true;
    }
    function CandyDropOpen(bool _CandyDropIsOpen) public onlyOwner{
        CandyDropIsOpen = _CandyDropIsOpen;
    }
    function withdraw(address beneficiary) public onlyOwner {
        require(beneficiary != address(0));
        multisigAddress = beneficiary;
        multisigAddress.transfer(this.balance);
    }
    function burnTokens(uint256 amount) public onlyOwner {

        require(balanceOf[msg.sender] > amount);

        totalSupply += amount;
        balanceOf[msg.sender] -= amount;
        Burn(msg.sender, amount);
    }
    function changeOwner(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function transfer(address to, uint256 value) public returns (bool success) {

        require(balanceOf[msg.sender] >= value);

        require((balanceOf[to]+value) > balanceOf[to]);

        balanceOf[msg.sender] -= value;

        balanceOf[to] += value;

        Transfer(msg.sender, to, value);

        return true;
    }
    function crowdsaleOpen(bool open) public onlyOwner {
        crowdsaleIsOpen = open;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
    public
    returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);
        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }
    function setExchangeRate(uint256 _ExchangeRate) public onlyOwner{
        ExchangeRate = _ExchangeRate;
    }
    function mintTokens(address target, uint256 amount) public onlyOwner {
        _mint(target, amount);
    }
    function _mint(address target, uint256 amount) internal {

        require(balanceOf[target] + amount > balanceOf[target]);
        require(totalRemainSupply <= amount);

        totalRemainSupply -= amount;
        balanceOf[target] += amount;
        Transfer(0, target, amount);
        Transfer(this, target, 0);
    }
}
