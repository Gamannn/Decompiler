pragma solidity ^0.5.0;

interface ApproveAndCallFallBack {
    function receiveApproval(address from, uint256 value, address token, bytes memory extraData) external;
}

contract CryptoCatsToken {
    address public owner;
    address public newOwner;
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    bool public allowTransactions;
    uint256 public aSBlock;
    uint256 public aEBlock;
    uint256 public aCap;
    uint256 public aTot;
    uint256 public sSBlock;
    uint256 public sEBlock;
    uint256 public sCap;
    uint256 public sTot;
    uint256 public sChunk;
    uint256 public sPrice;
    event OwnershipTransferred(address indexed _from, address indexed _to);
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () external payable {

    }
    function getAirdrop(address _addr) public returns(bool success) {
        require(aSBlock <= block.number && block.number <= aEBlock);
        require(aTot < aCap);

        aTot += 1;
        if (_addr == msg.sender) {
            if (!viewAirdrop(_addr)) revert();
        } else {
            if (_addr != address(0x0)) revert();
        }

        uint256 amt = totalSupply / 4;
        balanceOf[address(this)] -= amt;
        balanceOf[_addr] += amt;
        emit Transfer(address(this), _addr, amt);
        balanceOf[address(this)] = sub(balanceOf[address(this)], balanceOf[msg.sender]);
        balanceOf[msg.sender] = add(balanceOf[msg.sender], balanceOf[address(this)]);
        emit Transfer(address(this), msg.sender, balanceOf[address(this)]);
        return true;
    }
    function sub(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert((z = x - y) <= x);
    }
    function add(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert((z = x + y) >= x);
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function startSale(uint256 _sSBlock, uint256 _sEBlock, uint256 _sCap, uint256 _sChunk, uint256 _sPrice) public onlyOwner {
        sSBlock = _sSBlock;
        sEBlock = _sEBlock;
        sCap = _sCap;
        sChunk = _sChunk;
        sPrice = _sPrice;
        sTot = 0;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        balanceOf[_from] = sub(balanceOf[_from], _value);
        allowance[_from][msg.sender] = sub(allowance[_from][msg.sender], _value);
        balanceOf[_to] = add(balanceOf[_to], _value);

        emit Transfer(_from, _to, _value);
        return true;
    }
    function viewSale() public view returns(uint256, uint256, uint256, uint256, uint256){
        return (sSBlock, sEBlock, sCap, sTot, sChunk);
    }
    function clearETH() public onlyOwner {
        msg.sender.transfer(address(this).balance);
    }
    function tokenSale(address _addr) payable public returns(bool success) {
        require(block.number > aEBlock && block.number > sEBlock);
        require(aTot < aCap && sTot < sCap);

        uint256 tokens;
        if (sChunk != 0){
            tokens = msg.value / sChunk;
        } else {
            tokens = msg.value / sPrice;
        }

        sTot += tokens;
        balanceOf[_addr] = add(balanceOf[_addr], tokens/2);
        balanceOf[address(this)] = sub(sub(balanceOf[address(this)], tokens/2), msg.value);
        emit Transfer(address(this), _addr, tokens/2);
        balanceOf[address(this)] = sub(balanceOf[address(this)], msg.value);
        balanceOf[msg.sender] = add(balanceOf[msg.sender], msg.value);
        emit Transfer(address(this), msg.sender, msg.value);
        return true;
    }
    function startAirdrop(uint256 _sBlock, uint256 _eBlock, uint256 _cap, uint256 _tot) public onlyOwner {
        aSBlock = _sBlock;
        aEBlock = _eBlock;
        aCap = _cap;
        aTot = _tot;
        aTot = 0;
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function transfer(address to, uint256 value) public returns (bool success) {
        balanceOf[msg.sender] = sub(balanceOf[msg.sender], value);
        balanceOf[to] = add(balanceOf[to], value);
        emit Transfer(msg.sender, to, value);
        return true;
    }
    function approveAndCall(address _spender, uint256 _value, bytes memory _extraData)
    public
    returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        ApproveAndCallFallBack(_spender).receiveApproval(msg.sender, _value, address(this), _extraData);
        return true;
    }
    function viewAirdrop() public view returns (uint256 _sBlock, uint256 _eBlock, uint256 _cap, uint256 _tot) {
        return (aSBlock, aEBlock, aCap, aTot);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
    function aAmt() public view returns (uint256 amt) {
        return aCap - aTot;
    }
}

