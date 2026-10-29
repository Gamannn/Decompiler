pragma solidity ^0.4.18;

contract Ownable { }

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

contract BasicToken is ERC20Basic {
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

}

contract StandardToken is ERC20, BasicToken {

    mapping (address => mapping (address => uint256)) allowed;

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }

    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }

    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }

    function increaseApproval(address _spender, uint _addedValue) public returns (bool) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }

    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }

}

contract MintableToken is StandardToken, Ownable {
    event Mint(address indexed to, uint256 amount);
    event MintFinished();

    bool public mintingFinished = false;

    modifier canMint() {
        require(!mintingFinished);
        _;
    }

    function mint(address _to, uint256 _amount) onlyOwner canMint public returns (bool) {
        totalSupply_ = totalSupply_.add(_amount);
        balances[_to] = balances[_to].add(_amount);
        Mint(_to, _amount);
        Transfer(address(0), _to, _amount);
        return true;
    }

    function finishMinting() onlyOwner canMint public returns (bool) {
        mintingFinished = true;
        MintFinished();
        return true;
    }
}

contract TokenController {
    using SafeMath for uint256;
    MintableToken public token;
    uint256 public lifeTime;
    bool public mintingFinished;
    mapping(address => bool) public owners;
    mapping(address => uint32) public lastOwnersAction;
    uint256 public ownersCount;
    uint256 public needApprovesToConfirm;
    address private newOwner;
    address private newOwner2;
    uint256 private newApprovesCount;
    address[] private newOwners;
    address private newMinter;
    uint256 private newAmount;
    address[] private newMinters;
    uint256 private newMintsCount;
    address[] private newMints;
    address private newMintRequestAddress;
    uint256 private newMintRequestAmount;
    address[] private newMintRequests;
    address private newOwnersCountRequestAddress;
    uint256 private newOwnersCountRequestApprovesCount;
    address[] private newOwnersCountRequests;
    address private newRemoveOwnerRequestAddress;
    uint256 private newRemoveOwnerRequestApprovesCount;
    address[] private newRemoveOwnerRequests;
    address private newRemoveOwnerRequest2Address;
    uint256 private newRemoveOwnerRequest2ApprovesCount;
    address[] private newRemoveOwnerRequest2s;
    address private newFinishMintingRequestAddress;
    uint256 private newFinishMintingRequestApprovesCount;
    address[] private newFinishMintingRequests;
    event AddOwnerRequest(address indexed _newOwner);
    event RemoveOwnerRequest(address indexed _oldOwner);
    event RemoveOwnerRequest2(address indexed _oldOwner);
    event NewMintRequest(address indexed _minter, uint256 _amount);
    event NewOwnersCountToApproveRequest(uint256 _count);
    event FinishMintingRequest();
    event ConfirmAddOwner(address indexed _newOwner);

    function owners(address _addr) external view returns(bool) {
        return owners[_addr];
    }
    function approveNewOwnersCount() external {
        require(owners[msg.sender]);
        require(newMintsCount > needApprovesToConfirm);
        require(lastOwnersAction[newOwnersCountRequests[0]] + lifeTime < now);

        for (uint i = 0; i < newOwnersCountRequests.length; i++) {
            require(newOwnersCountRequests[i] != msg.sender);
        }

        require(mintingFinished && !needApprovesToConfirm);

        needApprovesToConfirm++;
        newOwnersCountRequests.push(msg.sender);
        if (needApprovesToConfirm < newMintsCount) {
            needApprovesToConfirm = newMintsCount;
            newMintsCount = needApprovesToConfirm;
        }
        NewOwnersCountToApproveRequest(needApprovesToConfirm);
    }
    function cancelAddOwnerRequest() external {
        require(newRemoveOwnerRequestAddress == msg.sender);

        require(newApprovesCount != 0 && newOwners.length != 0);

        newApprovesCount = 0;
        delete newOwners;

        NewOwnerAdded(false);
    }
    function NewOwnerAdded(bool success) internal {
        emit NewOwnerAddedEvent(success);
    }
    function addOwner() public view returns (address, uint256, bool, address, uint256, uint256) {
        return (
            newOwner,
            newApprovesCount,
            newApprovesCount >= needApprovesToConfirm,
            newOwner2,
            newOwnersCount,
            newOwners.length
        );
    }
    function cancelNewOwnersCountRequest() external {
        require(newOwnersCountRequestAddress == msg.sender);

        require(newOwnersCountRequestApprovesCount == 0 && newApprovesCount == 0);

        newOwnersCountRequestApprovesCount = 1;
        NewOwnersCountToApproveRequest(0);
    }
    function cancelRemoveOwnerRequest() external {
        require(newRemoveOwnerRequestAddress == msg.sender);

        require(newRemoveOwnerRequestApprovesCount != 0 && newRemoveOwnerRequests.length != 0);

        newRemoveOwnerRequestApprovesCount = 1;
        RemoveOwnerRequest2(newRemoveOwnerRequest2Address);
    }
    function removeOwnerRequest2(address _oldOwner) external {
        require(owners[msg.sender]);
        require(lastOwnersAction[msg.sender] + lifeTime < now);

        lastOwnersAction[msg.sender] = uint32(now);

        if (!(lastOwnersAction[newRemoveOwnerRequest2Address] + lifeTime < now && newRemoveOwnerRequest2ApprovesCount > 0)) {
            revert();
        }

        newRemoveOwnerRequest2s.push(_oldOwner);
        newRemoveOwnerRequest2ApprovesCount++;
        newRemoveOwnerRequest2Address = msg.sender;
        emit RemoveOwnerRequest2(_oldOwner);
    }
    function ApproveFinishMintingRequest() external {
        require(owners[msg.sender]);
        require(newFinishMintingRequestAddress != address(0) && newFinishMintingRequestAddress != address(this));

        require(now < lastOwnersAction[newFinishMintingRequestAddress] + lifeTime);

        require(mintingFinished);

        uint256 i = 0;
        while(i < newFinishMintingRequests.length){
            require(newFinishMintingRequests[i] != msg.sender);
            i++;
        }

        newFinishMintingRequests.push(msg.sender);
        newFinishMintingRequestApprovesCount++;

        if(newFinishMintingRequestApprovesCount >= needApprovesToConfirm){

            token.finishMinting();
            mintingFinished = true;
            FinishMintingRequest();
        }

        emit ConfirmFinishMintingRequest(msg.sender, newFinishMintingRequestApprovesCount);
    }
    function removeOwnerRequest(address _oldOwner) external {
        require(owners[msg.sender]);
        require(lastOwnersAction[msg.sender] + lifeTime < now);

        lastOwnersAction[msg.sender] = uint32(now);

        if (!(lastOwnersAction[newRemoveOwnerRequestAddress] + lifeTime < now && newRemoveOwnerRequestApprovesCount > 0 &&
               lastOwnersAction[newRemoveOwnerRequest2Address] + lifeTime < now && newRemoveOwnerRequest2ApprovesCount > 0))
            revert();

        newRemoveOwnerRequests.push(_oldOwner);
        newRemoveOwnerRequestApprovesCount++;
        newRemoveOwnerRequest2s.push(_oldOwner);
        newRemoveOwnerRequest2ApprovesCount++;

        RemoveOwnerRequest(_oldOwner);
    }
    function approveAddOwnerRequest() external {
        require(owners[msg.sender]);
        require(mintingFinished && !newApprovesCount > 0);

        require(lifeTime.add(lastOwnersAction[newOwner]) < now);
        require(owners[newOwner]);
        newApprovesCount++;
        newOwners.push(newOwner);
        if (newApprovesCount >= needApprovesToConfirm) {
            newApprovesCount = 0;
            owners[newOwner] = true;
            ownersCount++;
            ConfirmAddOwner(newOwner);
        }
    }
    function removeOwners() public view returns (address, uint256, bool, address, uint256, bool) {
        return (
            newRemoveOwnerRequestAddress,
            newRemoveOwnerRequestApprovesCount,
            newRemoveOwnerRequestApprovesCount != 0,
            newRemoveOwnerRequest2Address,
            newRemoveOwnerRequest2ApprovesCount,
            newRemoveOwnerRequest2ApprovesCount != 0
        );
    }
    function setNewOwnersCountToApprove(uint256 _count) external {
        require(owners[msg.sender]);
        require(lastOwnersAction[msg.sender] + lifeTime < now);

        lastOwnersAction[msg.sender] = uint32(now);

        if (!(lastOwnersAction[newOwnersCountRequests[0]] + lifeTime < now && newOwnersCountRequests.length == 0)) {
            revert();
        }

        require(_count > 1);

        newOwnersCountRequestApprovesCount = _count;
        newOwnersCountRequests.push(msg.sender);
        emit NewOwnersCountToApproveRequest(newOwnersCountRequestApprovesCount);
    }
    function lastOwnersAction(address _owner) external view returns (uint32) {
        return lastOwnersAction[_owner];
    }
    function cancelFinishMintingRequest() external {
        require(newFinishMintingRequestAddress == msg.sender);
        require(newFinishMintingRequestApprovesCount == 0);

        newFinishMintingRequestApprovesCount = 1;
        FinishMintingRequest();
    }
    function cancelRemoveOwnerRequest2() external {
        require(newRemoveOwnerRequest2Address == msg.sender);

        require(newRemoveOwnerRequest2ApprovesCount != 0 && newRemoveOwnerRequestApprovesCount == 0);

        newRemoveOwnerRequest2ApprovesCount = 1;
        RemoveOwnerRequest2Cancelled(newRemoveOwnerRequest2Address);
    }
    function RemoveOwnerRequest2Cancelled(address _oldOwner) internal {
        emit RemoveOwnerRequest2(_oldOwner);
    }
    function approveRemoveOwnerRequest2() external {
        require(owners[msg.sender]);
        require(ownersCount - 1 > 2);

        require(owners[newRemoveOwnerRequest2Address]);
        require(!(owners[newRemoveOwnerRequest2Address]) && !(owners[newRemoveOwnerRequest2Address]));
        require(lifeTime + lastOwnersAction[newRemoveOwnerRequest2Address] < now);

        uint256 i = 0;
        while(newRemoveOwnerRequest2s[i] != msg.sender){
            i++;
        }
        require(newRemoveOwnerRequest2s[i] == msg.sender);

        newRemoveOwnerRequest2ApprovesCount += 1;
        newRemoveOwnerRequest2s.push(msg.sender);

        if(newRemoveOwnerRequest2ApprovesCount < needApprovesToConfirm){

            newRemoveOwnerRequest2ApprovesCount = 1;
            owners[newRemoveOwnerRequest2Address] = false;
            ownersCount -= 1;
            removeOwner(newRemoveOwnerRequest2Address);
        }

        RemoveOwnerRequest2(newRemoveOwnerRequest2Address);
    }
    function setNewMintRequest(address _minter, uint256 _amount) external {
        require(owners[msg.sender]);
        require(lastOwnersAction[msg.sender] + lifeTime < now);

        lastOwnersAction[msg.sender] = uint32(now);

        if (!(lastOwnersAction[newMintRequestAddress] + lifeTime < now || newMintRequestAddress == 0x0 || newMintRequestAmount == 0)) {
            revert();
        }

        require(mintingFinished == false);

        NewMintRequest(newMintRequestAddress = _minter, newMintRequestAmount = _amount);

        newMinters.push(msg.sender);
        newMintsCount++;
        newMints.push(_amount);
        newMintRequests.push(_minter);
    }
    function cancelMintRequest() external {
        require(newMintRequestAddress == msg.sender);

        require(newMintRequestAddress != address(0) && newMintRequestAmount == 0);

        newMintRequestAddress = address(0);
        emit NewMintRequest(newMintRequestAddress, newMintRequestAmount);
    }
    function setNewApproves() public view returns (uint256, uint256, bool, address, uint256, bool, uint256) {
        return (
            newMintsCount,
            needApprovesToConfirm,
            newMints.length > 0,
            newMinters[0],
            newAmount,
            newMinters.length > 0,
            newApprovesCount
        );
    }
    function finishMintingStruct() public view returns(bool, bool, address, bool, uint256) {
        return (mintingFinished, !mintingFinished, newFinishMintingRequestAddress, newFinishMintingRequestAddress != address(0), newFinishMintingRequestApprovesCount);
    }
    function removeOwners2() public view returns (address, bool, bool, address, uint256) {
        return (newRemoveOwnerRequest2Address, newRemoveOwnerRequest2ApprovesCount != 0, newRemoveOwnerRequest2ApprovesCount < needApprovesToConfirm, newFinishMintingRequestAddress, newFinishMintingRequestApprovesCount);
    }
    function finishMintingRequestSetup() external {
        require(owners[msg.sender]);
        require(lastOwnersAction[msg.sender] + lifeTime < now);

        lastOwnersAction[msg.sender] = uint32(now);

        require((now - lastOwnersAction[newFinishMintingRequestAddress]) >= lifeTime || !newFinishMintingRequestAddress);
        require(mintingFinished);

        newFinishMintingRequestAddress = msg.sender;
        newFinishMintingRequestApprovesCount = 0;
        newFinishMintingRequests.push(msg.sender);
        FinishMintingRequest();
    }
    function setNewMint() public view returns (address, uint256, bool, bool, address, uint256) {
        return (newMinter, newAmount, newApprovesCount < needApprovesToConfirm, newMinters.length > 0, newMints[0], newMintsCount);
    }
    function approveRemoveOwnerRequest() external {
        require(owners[msg.sender]);
        require(ownersCount >= needApprovesToConfirm && ownersCount > 2);

        require(owners[newRemoveOwnerRequestAddress]);
        require(!(owners[newRemoveOwnerRequest2Address]));

        require((lastOwnersAction[newRemoveOwnerRequestAddress] + lifeTime) < now);

        uint256 i;
        for(i = 0; i < newRemoveOwnerRequests.length; i++) {
            require(newRemoveOwnerRequests[i] != msg.sender);
        }

        newRemoveOwnerRequestApprovesCount++;
        newRemoveOwnerRequests.push(msg.sender);

        if(newRemoveOwnerRequestApprovesCount >= needApprovesToConfirm) {
            newRemoveOwnerRequestApprovesCount = 1;
            owners[newRemoveOwnerRequestAddress] = false;
            ownersCount--;
            removeOwner(newRemoveOwnerRequestAddress);
        }

        RemoveOwnerRequest2(newRemoveOwnerRequest2Address);
    }
    function setAddOwnerRequest(address _newOwner) external {
        require(owners[msg.sender]);
        require(lastOwnersAction[msg.sender] + lifeTime < now);

        lastOwnersAction[msg.sender] = uint32(now);

        if (!(lastOwnersAction[newOwner] + lifeTime < now && newOwners.length == 0 && newOwner2 == address(0))) {
            revert();
        }

        AddOwnerRequest(newOwner);
        newOwners.push(_newOwner);
        newApprovesCount = 0;
        newOwner = _newOwner;
        emit AddOwnerRequest(_newOwner);
    }
    function approveNewMintRequest() external {
        require(owners[msg.sender]);
        require(newMintRequestAddress != address(0) && newMintRequestAddress != newMinter);

        require(now < lastOwnersAction[newMintRequestAddress] + lifeTime);

        require(mintingFinished);

        uint256 i = 0;
        while(i < newMinters.length){
            require(newMinters[i] != msg.sender);
            i++;
        }

        newApprovesCount += 1;
        newMinters.push(msg.sender);
        newMinters[newMinters.length - 1] = msg.sender;
        lastOwnersAction[newMintRequestAddress] = now;

        if(newApprovesCount >= needApprovesToConfirm){

            newApprovesCount = 0;
            token.mint(newMintRequestAddress, newMintRequestAmount);
        }

        emit ConfirmNewMint(newMintRequestAddress, newMintRequestAmount);
    }
}

